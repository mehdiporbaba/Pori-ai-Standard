"""Filtered, paginated queries over the existing local Pori index; no automatic refresh."""
from pathlib import Path
import ast
import re
import sys
sys.dont_write_bytecode = True
import pori_index as base
from pori_local import OUTPUT_LIMIT, checked, digest, json_bytes, read_bytes, relpath, require
from pori_efficiency_common import Parser, cli

KINDS = ('class','interface','enum','type','function','record','namespace','const','let','var','import')


def query(project, name, path, kind, mode, limit, cursor, reviewed):
    project = checked(project, True)
    require(reviewed and (name is not None or (path is not None and kind is not None)), 'Review scope and narrow query')
    require(name is None or base.SYMBOL.fullmatch(name), 'Invalid symbol')
    require(kind is None or kind in KINDS, 'Invalid kind')
    require(mode in ('exact','prefix','contains') and type(limit) is int and 1 <= limit <= 12, 'Invalid query mode or limit')
    scope = relpath(path) if path else None
    require(scope is None or base.allowed_parts(scope), 'Excluded scope')
    prior = base.load_cache(project)
    require(prior is not None, 'Explicit index refresh required')
    cache, snapshot = prior
    key = digest(json_bytes([name,path,kind,mode]))
    offset = 0
    if cursor:
        bits = cursor.split(':')
        require(len(bits)==3 and bits[0]==snapshot and bits[1]==key and re.fullmatch(r'[0-9]{1,6}',bits[2]), 'Cursor does not match snapshot/query')
        offset = int(bits[2])
    candidates = []
    needle = name.casefold() if name else None
    for file, entry in cache['files'].items():
        p = relpath(file)
        if scope is not None and p != scope and scope not in p.parents: continue
        for row in entry['symbols']:
            n = row['name'].casefold()
            if kind is not None and kind != row['kind']: continue
            if needle is not None and not (n == needle if mode == 'exact' else n.startswith(needle) if mode == 'prefix' else needle in n): continue
            candidates.append((0 if n == needle else 1 if needle and n.startswith(needle) else 2, file, row['start'], row))
    candidates.sort(key=lambda x:(x[0],x[1],x[2],x[3]['name'],x[3]['kind'],x[3]['end']))
    require(offset <= len(candidates), 'Cursor outside query')
    results, live = [], {}
    stale = scanned = 0
    out = {'status': 'snapshot_candidates', 'snapshot': snapshot, 'snapshot_matches': len(candidates), 'results': results, 'complete': False}
    for _, file, _, row in candidates[offset:offset+24]:
        if file not in live:
            try:
                p = base.source_path(project, file); raw = read_bytes(p, base.MAX_FILE)
                live[file] = base.extract(p, raw) if digest(raw) == cache['files'][file]['sha256'] else None
            except (OSError, ValueError): live[file] = None
        current = live[file]
        if current is None or row not in current['symbols']:
            scanned += 1; stale += 1; continue
        results.append({'path': file, **row, 'parser': current['parser'], 'sha256': cache['files'][file]['sha256']})
        if len(json_bytes(out)) > OUTPUT_LIMIT - 512:
            results.pop()
            require(scanned > 0, 'Result exceeds budget; narrow scope')
            break
        scanned += 1
        if len(results) >= limit: break
    end = offset + scanned
    out.update({'checked_candidates': scanned, 'stale_or_invalid': stale, 'next_cursor': f'{snapshot}:{key}:{end}' if end < len(candidates) else None,
                'refresh_needed_for_new_or_changed_nonmatching_files': True})
    return out


JS_IMPORT = re.compile(r'''^\s*(?:import\s+(?:[^;'"\n]*?\s+from\s+)?|export\s+[^;'"\n]*?\s+from\s+)["']([^"'\n]{1,160})["']''')


def imports(project, path, reviewed):
    require(reviewed, 'Review source and module names')
    project = checked(project, True); p = base.source_path(project, path)
    raw = read_bytes(p, base.MAX_FILE); source = raw.decode('utf-8-sig')
    require('\x00' not in source, 'Binary source')
    found = []
    if p.suffix.lower() == '.py':
        tree = ast.parse(source)
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                for a in n.names: found.append((n.lineno, a.name))
            elif isinstance(n, ast.ImportFrom): found.append((n.lineno, '.'*n.level+(n.module or '')))
        parser = 'python_ast_imports'
    elif p.suffix.lower() in ('.js','.jsx','.ts','.tsx'):
        for i,line in enumerate(source.splitlines(),1):
            m = JS_IMPORT.match(line)
            if m: found.append((i,m.group(1)))
        parser = 'single_line_lexical_import_export_hints'
    else:
        raise ValueError('Unsupported import hint language')
    results = []
    out = {'status': 'import_hints_only','parser': parser,'path': path,'sha256': digest(raw),'candidate_count': len(found),'results': results,'complete_dependency_graph': False}
    for i,mod in sorted(set(found))[:12]:
        results.append({'line':i,'module':mod})
        if len(json_bytes(out)) > OUTPUT_LIMIT - 128: results.pop(); break
    out['omitted'] = len(set(found))-len(results)
    return out


def main():
    p = Parser(description=__doc__); p.add_argument('--project', type=Path, default=Path.cwd())
    sub = p.add_subparsers(dest='mode', required=True)
    q = sub.add_parser('query'); q.add_argument('--name'); q.add_argument('--path'); q.add_argument('--kind', choices=KINDS); q.add_argument('--match', choices=('exact','prefix','contains'), default='exact'); q.add_argument('--limit', type=int, default=8); q.add_argument('--cursor'); q.add_argument('--reviewed-scope', action='store_true')
    i = sub.add_parser('imports'); i.add_argument('--path', required=True); i.add_argument('--reviewed-content', action='store_true')
    a = p.parse_args()
    return query(a.project,a.name,a.path,a.kind,a.match,a.limit,a.cursor,a.reviewed_scope) if a.mode == 'query' else imports(a.project,a.path,a.reviewed_content)


if __name__ == '__main__':
    raise SystemExit(cli(main))
