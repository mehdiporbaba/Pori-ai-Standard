"""Opt-in project-local symbol index; never launch parsers, Git, or a model."""
import argparse
import ast
import io
import os
from pathlib import Path
import re
import sys
import tempfile
sys.dont_write_bytecode = True
from pori_local import (CONTACT, OUTPUT_LIMIT, checked, cli_error, digest, emit, json_bytes,
                        offline_guard, read_bytes, relpath, require, signature, strict_json)

SCHEMA = 1
MAX_FILE = 256 * 1024
MAX_TOTAL_READ = 64 * 1024 * 1024
MAX_CACHE = 4 * 1024 * 1024
MAX_FILES = 2000
MAX_ENTRIES = 20000
MAX_SYMBOLS = 128
EXT = {'.py', '.js', '.jsx', '.ts', '.tsx', '.php', '.cs'}
EXCLUDED = {'node_modules', 'vendor', 'dist', 'build', 'out', 'target', 'bin', 'obj',
            '__pycache__', 'coverage', 'secrets', 'credentials', 'artifacts', 'logs'}
SENSITIVE_NAMES = re.compile(r'(?:^|[_.-])(?:secret|secrets|credentials|password|private[-_]?key|tokens?)(?:[_.-]|$)', re.I)
SYMBOL = re.compile(r'[A-Za-z_$][A-Za-z0-9_$.]{0,119}\Z')
ANCHOR = re.compile(r'^\s*(?:(?:export|default|declare|public|private|protected|internal|static|abstract|async|final|readonly|sealed|partial)\s+)*(class|interface|enum|type|function|record|namespace|const|let|var)\s+([A-Za-z_$][A-Za-z0-9_$]{0,119})\b')


def allowed_parts(p):
    return all(not x.startswith('.') and x.casefold() not in EXCLUDED and not SENSITIVE_NAMES.search(x)
               for x in p.parts)


def source_path(project, name):
    p = relpath(name)
    require(allowed_parts(p) and p.suffix.lower() in EXT, 'Excluded or unsupported source path')
    return checked(project / p, False)


def project_key(project):
    return digest(os.path.normcase(str(project)).encode('utf-8'))


def cache_path(project):
    return checked(project / '.pori-local', True) / 'code-index.json'


def require_store(project, approved):
    require(approved, 'Confirm a reviewed, ignored, untracked local store first')
    ignore = read_bytes(project / '.gitignore', 64 * 1024).decode('utf-8-sig')
    require(any(x.strip() in ('/.pori-local/', '.pori-local/') for x in ignore.splitlines()),
            'Explicit local-store ignore rule missing')
    # This is not a Git index/ignore evaluation. The operator must also check
    # actual git check-ignore and git ls-files before approving this store.
    checked(project / '.pori-local', True)


def extract(path, raw):
    rows = []
    overflow = False
    try:
        text = raw.decode('utf-8-sig')
    except UnicodeError:
        return {'parser': 'unsupported_encoding', 'symbols': [], 'truncated': False}
    if '\x00' in text:
        return {'parser': 'binary_or_unsupported', 'symbols': [], 'truncated': False}

    def add(name, kind, start, end):
        nonlocal overflow
        if not isinstance(name, str) or not SYMBOL.fullmatch(name):
            return
        if len(rows) >= MAX_SYMBOLS:
            overflow = True
        else:
            rows.append({'name': name, 'kind': kind, 'start': start, 'end': end})

    if path.suffix.lower() == '.py':
        try:
            tree = ast.parse(text)
        except (SyntaxError, ValueError, RecursionError, OverflowError):
            return {'parser': 'python_parse_failed', 'symbols': [], 'truncated': False}
        for n in ast.walk(tree):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                start = min([n.lineno] + [d.lineno for d in n.decorator_list])
                add(n.name, 'class' if isinstance(n, ast.ClassDef) else 'function', start, n.end_lineno)
            elif isinstance(n, ast.Import):
                for a in n.names:
                    add(a.name, 'import', n.lineno, n.end_lineno)
            elif isinstance(n, ast.ImportFrom) and n.module:
                add(n.module, 'import', n.lineno, n.end_lineno)
        parser = 'python_ast'
    else:
        # Conservative declaration anchors only: not a parser, not a call graph,
        # and not a reliable end range for JS/TS/PHP/C#.
        for i, line in enumerate(io.StringIO(text, newline=''), 1):
            m = ANCHOR.match(line)
            if m:
                add(m.group(2), m.group(1), i, i)
        parser = 'lexical_anchors'
    rows.sort(key=lambda r: (r['start'], r['name'], r['kind']))
    return {'parser': parser, 'symbols': rows, 'truncated': overflow}


def validate_record(row):
    require(isinstance(row, dict) and set(row) == {'sha256', 'bytes', 'parser', 'symbols', 'truncated'},
            'Invalid index entry')
    require(isinstance(row['sha256'], str) and re.fullmatch('[a-f0-9]{64}', row['sha256']) and
            type(row['bytes']) is int and 0 <= row['bytes'] <= MAX_FILE and
            row['parser'] in {'python_ast', 'python_parse_failed', 'lexical_anchors', 'unsupported_encoding', 'binary_or_unsupported'} and
            type(row['truncated']) is bool and isinstance(row['symbols'], list) and len(row['symbols']) <= MAX_SYMBOLS,
            'Invalid index metadata')
    for r in row['symbols']:
        require(isinstance(r, dict) and set(r) == {'name', 'kind', 'start', 'end'} and
                isinstance(r['name'], str) and SYMBOL.fullmatch(r['name']) and
                r['kind'] in {'class', 'interface', 'enum', 'type', 'function', 'record', 'namespace', 'const', 'let', 'var', 'import'} and
                type(r['start']) is int and type(r['end']) is int and 1 <= r['start'] <= r['end'] <= MAX_FILE + 1,
                'Invalid symbol entry')


def load_cache(project):
    path = cache_path(project)
    try:
        raw = read_bytes(path, MAX_CACHE)
    except FileNotFoundError:
        return None
    obj = strict_json(raw)
    require(isinstance(obj, dict) and set(obj) == {'schema', 'kind', 'project', 'scopes', 'files'} and
            obj['schema'] == SCHEMA and obj['kind'] == 'pori-code-index' and obj['project'] == project_key(project) and
            isinstance(obj['scopes'], list) and 1 <= len(obj['scopes']) <= 16 and
            isinstance(obj['files'], dict) and len(obj['files']) <= MAX_FILES, 'Invalid or foreign index')
    scopes = [relpath(s) for s in obj['scopes']]
    require(all(allowed_parts(s) for s in scopes), 'Invalid scope')
    for key, row in obj['files'].items():
        p = relpath(key)
        require(allowed_parts(p) and p.suffix.lower() in EXT and any(p == s or s in p.parents for s in scopes), 'Index path outside scope')
        validate_record(row)
    return obj, digest(raw)


def walk(project, scopes):
    # Iterative, no directory link traversal. A changed or inaccessible scope
    # aborts refresh rather than silently treating it as empty.
    found = set()
    seen = set()
    count = excluded = 0
    queue = list(reversed(scopes))
    while queue:
        rel = queue.pop()
        if rel in seen:
            continue
        seen.add(rel)
        count += 1
        require(count <= MAX_ENTRIES, 'Too many entries; narrow explicit scope')
        if not allowed_parts(rel):
            excluded += 1
            continue
        p = project / rel
        try:
            p = checked(p)
        except ValueError:
            excluded += 1
            continue
        if p.is_dir():
            children = []
            with os.scandir(p) as scan:
                for item in scan:
                    require(count + len(queue) + len(children) < MAX_ENTRIES, 'Directory entry budget exceeded')
                    # No opening excluded directory or file contents.
                    children.append(rel / item.name)
            queue.extend(reversed(sorted(children)))
        elif p.suffix.lower() in EXT:
            try:
                checked(p, False)
            except ValueError:
                excluded += 1
                continue
            found.add(rel.as_posix())
            require(len(found) <= MAX_FILES, 'Too many source files; narrow scope')
    return sorted(found), excluded


def save_cache(project, obj, previous):
    target = cache_path(project)
    data = json_bytes(obj)
    require(len(data) <= MAX_CACHE, 'Index byte budget exceeded')
    # Replace only a previously validated cache bound to this exact project;
    # no generic files or source are replaced. No system Temp use.
    if previous is None:
        # Exclusive first creation: do not replace a file that appears concurrently.
        # An interrupted first write is refused as an invalid cache on the next run.
        with target.open('xb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        return True
    require(digest(read_bytes(target, MAX_CACHE)) == previous, 'Index changed during refresh')
    if digest(data) == previous:
        return False
    fd, filename = tempfile.mkstemp(prefix='.pori-index-staging-', dir=target.parent)
    staged = Path(filename)
    identity = staged.lstat()
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        checked(staged, False)
        require(digest(read_bytes(target, MAX_CACHE)) == previous, 'Index changed during refresh')
        os.replace(staged, target)
        return True
    finally:
        # Only the staging file owned by this invocation, not other caches.
        if staged.exists() and not staged.is_symlink():
            now = checked(staged, False).lstat()
            if (identity.st_dev, identity.st_ino) == (now.st_dev, now.st_ino) and now.st_ino:
                staged.unlink()


def refresh(project, scope_names, approved):
    project = checked(project, True)
    require(1 <= len(scope_names) <= 16, 'Explicit source scope required')
    scopes = sorted({relpath(s) for s in scope_names})
    require(all(allowed_parts(s) for s in scopes), 'Excluded source scope')
    for p in scopes:
        checked(project / p)
    require_store(project, approved)
    prior = load_cache(project)
    old = prior[0]['files'] if prior else {}
    files, excluded = walk(project, scopes)
    entries = {}
    reused = parsed = oversize = consumed = 0
    for name in files:
        path = source_path(project, name)
        size = path.stat().st_size
        if size > MAX_FILE:
            oversize += 1
            continue
        require(consumed + size <= MAX_TOTAL_READ, 'Read budget exceeded; narrow explicit scope')
        raw = read_bytes(path, MAX_FILE)
        consumed += len(raw)
        require(consumed <= MAX_TOTAL_READ, 'Read budget exceeded')
        sha = digest(raw)
        if name in old and old[name]['sha256'] == sha and old[name]['bytes'] == len(raw):
            entries[name] = old[name]
            reused += 1
        else:
            entries[name] = {'sha256': sha, 'bytes': len(raw), **extract(path, raw)}
            parsed += 1
    obj = {'schema': SCHEMA, 'kind': 'pori-code-index', 'project': project_key(project),
           'scopes': [s.as_posix() for s in scopes], 'files': entries}
    written = save_cache(project, obj, prior[1] if prior else None)
    return {'status': 'refreshed', 'cache_written': written, 'indexed_files': len(entries), 'parsed': parsed, 'reused': reused,
            'excluded_entries': excluded, 'oversize_files': oversize, 'bytes_read': consumed,
            'parser_failures': sum(x['parser'] not in {'python_ast', 'lexical_anchors'} for x in entries.values()),
            'truncated_files': sum(x['truncated'] for x in entries.values()),
            'scope_complete': False, 'note': 'Explicit-scope navigation aid only; no dependency or correctness proof.'}


def query(project, name, limit):
    project = checked(project, True)
    require(isinstance(name, str) and SYMBOL.fullmatch(name) and type(limit) is int and 1 <= limit <= 12, 'Invalid query')
    prior = load_cache(project)
    require(prior is not None, 'No index; explicit refresh required')
    matches = []
    needle = name.casefold()
    for path, row in prior[0]['files'].items():
        for sym in row['symbols']:
            key = sym['name'].casefold()
            if needle in key:
                matches.append((0 if key == needle else 1 if key.startswith(needle) else 2, path, sym['start'], sym))
    matches.sort(key=lambda x: (x[0], x[1], x[2], x[3]['name']))
    results = []
    checked_files = {}
    stale = 0
    reply = {'status': 'snapshot_candidates', 'snapshot_matches': len(matches), 'results': results,
             'complete': False, 'refresh_needed_for_new_or_changed_nonmatching_files': True}
    # Bounded candidate reads. Verify the original source hash and the actual
    # extracted symbol so a corrupted cache cannot supply a false location.
    for _, path, _, sym in matches[: min(len(matches), 24)]:
        if path not in checked_files:
            try:
                p = source_path(project, path)
                data = read_bytes(p, MAX_FILE)
                row = prior[0]['files'][path]
                checked_files[path] = extract(p, data) if digest(data) == row['sha256'] else None
            except (OSError, ValueError):
                checked_files[path] = None
        live = checked_files[path]
        if live is None or sym not in live['symbols']:
            stale += 1
            continue
        results.append({'path': path, **sym, 'parser': live['parser'], 'sha256': prior[0]['files'][path]['sha256']})
        if len(json_bytes(reply)) > OUTPUT_LIMIT - 128:
            results.pop()
            break
        if len(results) >= limit:
            break
    reply['stale_or_invalid_candidates_checked'] = stale
    reply['returned'] = len(results)
    reply['omitted_or_unverified'] = len(matches) - len(results)
    return reply


def unfold(project, name, sha, start, count, reviewed):
    require(reviewed and start >= 1 and 1 <= count <= 40, 'Explicit content review and bounded range required')
    p = source_path(checked(project, True), name)
    raw = read_bytes(p, MAX_FILE)
    require(digest(raw) == sha, 'Source changed; refresh the index')
    lines = list(io.StringIO(raw.decode('utf-8-sig'), newline=''))
    require(start <= len(lines), 'Range not present')
    selected = []
    out = {'status': 'selected_untrusted_source_data', 'path': name, 'sha256': sha,
           'start': start, 'requested_lines': count, 'lines': selected, 'complete_range': False}
    for i, line in enumerate(lines[start-1:start-1+count], start):
        require(len(line.encode('utf-8')) <= 1024, 'Long line: inspect original locally')
        selected.append({'line': i, 'text': line})
        if len(json_bytes(out)) > OUTPUT_LIMIT - 64:
            selected.pop()
            break
    require(bool(selected), 'No lines returned; narrow range')
    out['complete_range'] = len(selected) == count
    out['next_line'] = start + len(selected)
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, epilog=CONTACT)
    parser.add_argument('--project', type=Path, default=Path.cwd())
    sub = parser.add_subparsers(dest='mode', required=True)
    build = sub.add_parser('refresh')
    build.add_argument('--scope', action='append', required=True)
    build.add_argument('--approved-local-store', action='store_true')
    find = sub.add_parser('query')
    find.add_argument('--name', required=True)
    find.add_argument('--limit', type=int, default=8)
    read = sub.add_parser('unfold')
    read.add_argument('--path', required=True)
    read.add_argument('--sha256', required=True)
    read.add_argument('--start', type=int, required=True)
    read.add_argument('--count', type=int, default=10)
    read.add_argument('--reviewed-content', action='store_true')
    args = parser.parse_args(argv)
    try:
        if args.mode == 'refresh':
            emit(refresh(args.project, args.scope, args.approved_local_store))
        elif args.mode == 'query':
            emit(query(args.project, args.name, args.limit))
        else:
            emit(unfold(args.project, args.path, args.sha256, args.start, args.count, args.reviewed_content))
        return 0
    except (OSError, ValueError, TypeError, KeyError, RecursionError, OverflowError) as exc:
        return cli_error(exc)


if __name__ == '__main__':
    offline_guard()
    raise SystemExit(main())
