"""Run reviewed synchronous commands with private, owned scratch and evidence."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import time
import uuid

ROOT_MARKER = '.pori-scratch-root.json'
RUN_MARKER = '.pori-run.json'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def checked(path, directory=None):
    path = Path(os.path.abspath(path))
    for component in (*reversed(path.parents), path):
        info = component.lstat()
        require(not stat.S_ISLNK(info.st_mode) and not (getattr(info, 'st_file_attributes', 0) & 0x400),
                f'Link or reparse point: {component}')
    info = path.lstat()
    if directory is not None:
        require(stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode), f'Wrong file type: {path}')
    return path


def ensure_directory(path):
    path = Path(os.path.abspath(path))
    if not path.exists():
        ensure_directory(path.parent)
        path.mkdir(mode=0o700, exist_ok=True)
    return checked(path, True)


def write_json(path, value):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


def read_json(path):
    return json.loads(checked(path, False).read_text(encoding='utf-8'))


def identity(path):
    info = path.lstat()
    require(info.st_ino != 0, 'Directory identity unavailable; retain scratch')
    return [info.st_dev, info.st_ino]


def within(child, parent):
    return child == parent or parent in child.parents


def roots(project, scratch_root):
    project = checked(project, True)
    local = ensure_directory(project / '.pori-local')
    evidence = ensure_directory(local / 'evidence')
    scratch = Path(os.path.abspath(scratch_root or local / 'scratch'))
    require(not within(project, scratch) and not within(scratch, evidence) and not within(evidence, scratch),
            'Scratch root overlaps project/evidence')
    require(not within(scratch, project) or scratch == local / 'scratch', 'Use the dedicated local scratch path inside project')
    scratch = ensure_directory(scratch)
    expected = {'schema': 1, 'kind': 'pori-scratch-root', 'project': str(project)}
    marker = scratch / ROOT_MARKER
    if not marker.exists():
        require(not any(scratch.iterdir()), 'Unmarked non-empty scratch root')
        write_json(marker, expected)
    require(read_json(marker) == expected, 'Scratch root belongs to a different project')
    return project, scratch, evidence


def size_tree(folder):
    folder = checked(folder, True)
    total = 0
    for entry in folder.iterdir():
        checked(entry)
        info = entry.lstat()
        if stat.S_ISDIR(info.st_mode):
            total += size_tree(entry)
        elif stat.S_ISREG(info.st_mode):
            require(info.st_nlink == 1, f'Hard-linked file: {entry}')
            total += info.st_size
        else:
            raise ValueError(f'Unsupported entry: {entry}')
    return total


def free(path):
    try:
        return shutil.disk_usage(path).free
    except OSError:
        return None


def c_free():
    return free('C:\\') if os.name == 'nt' else None


def resolve_commands(commands):
    require(isinstance(commands, list) and commands, 'At least one command is required')
    result = []
    for argv in commands:
        require(isinstance(argv, list) and argv and all(isinstance(s, str) and s and '\x00' not in s for s in argv),
                'Commands must be nonempty argv arrays')
        program = shutil.which(argv[0])
        require(program is not None, f'Executable not found: {argv[0]}')
        require(Path(program).suffix.lower() not in ('.bat', '.cmd'), 'Use a reviewed native executable, not a batch shim')
        result.append([os.path.abspath(program), *argv[1:]])
    return result


def preserve_files(scratch, evidence, names):
    artifacts = []
    for name in names:
        rel = Path(name)
        require(not rel.is_absolute() and not rel.drive and '..' not in rel.parts and rel.parts and rel != Path(RUN_MARKER),
                f'Invalid artifact name: {name}')
        source = checked(scratch / rel, False)
        target = evidence / 'artifacts' / rel
        ensure_directory(target.parent)
        digest = hashlib.sha256()
        with source.open('rb') as src, target.open('xb') as dst:
            for block in iter(lambda: src.read(1024 * 1024), b''):
                digest.update(block)
                dst.write(block)
        artifacts.append({'path': rel.as_posix(), 'sha256': digest.hexdigest(), 'bytes': target.stat().st_size})
    return artifacts


def run(commands, *, project, scratch_root=None, joined=False, keep=False, preserve=()):
    """joined is an explicit contract: adapter waits for all descendants and closes handles."""
    commands = resolve_commands(commands)
    project, root, evidence_root = roots(project, scratch_root)
    run_id = str(uuid.uuid4())
    scratch = root / ('run-' + run_id)
    evidence = evidence_root / ('run-' + run_id)
    scratch.mkdir(mode=0o700)
    evidence.mkdir(mode=0o700)
    marker = {'schema': 1, 'run_id': run_id, 'project': str(project), 'scratch': str(scratch),
              'root_identity': identity(root), 'scratch_identity': identity(scratch)}
    write_json(scratch / RUN_MARKER, marker)
    write_json(evidence / 'manifest.json', {**marker, 'created_epoch': time.time(), 'joined_contract': joined})
    result = {'schema': 1, 'run_id': run_id, 'scratch': str(scratch), 'evidence': str(evidence),
              'free_c_before': c_free(), 'free_scratch_before': free(root), 'steps': [], 'artifacts': [],
              'scratch_bytes_before_cleanup': None, 'scratch_bytes_remaining': None, 'logical_bytes_removed': None,
              'input_tokens': None, 'cached_input_tokens': None, 'output_tokens': None, 'reasoning_tokens': None,
              'cleanup': 'retained', 'errors': []}
    started = time.monotonic()
    code = 1
    env = {**os.environ, 'TEMP': str(scratch), 'TMP': str(scratch), 'TMPDIR': str(scratch),
           'PORI_SCRATCH': str(scratch), 'PORI_EVIDENCE': str(evidence), 'PORI_RUN_ID': run_id}
    proc = None
    possible_live_descendants = False
    try:
        for i, argv in enumerate(commands, 1):
            before = time.monotonic()
            log = evidence / f'step-{i:02}.log'
            with log.open('xb') as stream:
                proc = subprocess.Popen(argv, cwd=project, env=env, stdin=subprocess.DEVNULL,
                                        stdout=stream, stderr=subprocess.STDOUT, shell=False,
                                        start_new_session=(os.name != 'nt'))
                code = proc.wait()
                if os.name != 'nt':
                    try:
                        os.killpg(proc.pid, 0)
                    except ProcessLookupError:
                        pass
                    except PermissionError:
                        possible_live_descendants = True
                    else:
                        possible_live_descendants = True
                proc = None
            result['steps'].append({'step': i, 'exit_code': code, 'seconds': round(time.monotonic() - before, 3), 'log': log.name})
            if code != 0 or possible_live_descendants:
                break
        if code == 0 and not possible_live_descendants:
            result['artifacts'] = preserve_files(scratch, evidence, preserve)
    except KeyboardInterrupt:
        code = 130
        result['errors'].append('Interrupted; scratch retained for process review')
        if proc is not None and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
    except Exception as exc:
        code = code or 1
        result['errors'].append(f'{type(exc).__name__}: {exc}')
    finally:
        result['free_c_before_cleanup'] = c_free()
        try:
            require(identity(checked(root, True)) == marker['root_identity'], 'Root replaced')
            require(identity(checked(scratch, True)) == marker['scratch_identity'], 'Scratch replaced')
            require(read_json(scratch / RUN_MARKER) == marker, 'Run ownership marker differs')
            require(scratch.parent == root and scratch.name == 'run-' + run_id, 'Scratch path mismatch')
            before = size_tree(scratch)
            result['scratch_bytes_before_cleanup'] = before
            if code == 0 and joined and not keep and not possible_live_descendants:
                shutil.rmtree(scratch)
                require(not scratch.exists(), 'Scratch directory still exists')
                result['cleanup'] = 'removed'
                result['scratch_bytes_remaining'] = 0
                result['logical_bytes_removed'] = before
            else:
                result['scratch_bytes_remaining'] = before
                result['logical_bytes_removed'] = 0
                result['cleanup'] = 'retained_explicit' if keep else 'retained_failure' if code else 'retained_unverified'
                if code == 0 and not keep:
                    code = 1
                    result['errors'].append('Cleanup not authorized or descendants may remain')
        except Exception as exc:
            code = code or 1
            result['cleanup'] = 'retained_or_partial'
            result['errors'].append(f'Cleanup refused or incomplete: {exc}')
        result['free_c_after_cleanup'] = c_free()
        result['free_scratch_after'] = free(root)
        result['seconds'] = round(time.monotonic() - started, 3)
        result['exit_code'] = code if code >= 0 else 128 + abs(code)
        write_json(evidence / 'receipt.json', result)
    return result


def inventory(project, scratch_root):
    """Read-only; never delete an old run, even if its marker looks valid."""
    project, root = checked(project, True), checked(scratch_root, True)
    require(read_json(root / ROOT_MARKER) == {'schema': 1, 'kind': 'pori-scratch-root', 'project': str(project)},
            'Unrecognized scratch root')
    rows = []
    for path in sorted(root.iterdir()):
        if path.name == ROOT_MARKER:
            continue
        row = {'path': str(path), 'bytes': None, 'status': 'unverified; do not delete'}
        try:
            marker = read_json(checked(path, True) / RUN_MARKER)
            require(marker.get('project') == str(project) and marker.get('scratch') == str(path)
                    and marker.get('root_identity') == identity(root) and marker.get('scratch_identity') == identity(path),
                    'Ownership mismatch')
            row['bytes'] = size_tree(path)
            row['status'] = 'marker matches; process/retention review still required'
        except (OSError, ValueError, TypeError, AttributeError):
            pass
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog="Official website: https://baranai.ir | Telegram: @porbaba (https://t.me/porbaba)")
    sub = parser.add_subparsers(dest='mode', required=True)
    invoke = sub.add_parser('run')
    invoke.add_argument('--project', type=Path, default=Path.cwd())
    invoke.add_argument('--scratch-root', type=Path)
    invoke.add_argument('--joined', action='store_true', help='Reviewed synchronous adapter; all descendants have stopped')
    invoke.add_argument('--keep', action='store_true')
    invoke.add_argument('--preserve', action='append', default=[])
    invoke.add_argument('command', nargs=argparse.REMAINDER)
    audit = sub.add_parser('inventory')
    audit.add_argument('--project', type=Path, default=Path.cwd())
    audit.add_argument('--scratch-root', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.mode == 'inventory':
            print(json.dumps(inventory(args.project, args.scratch_root), ensure_ascii=False, indent=2))
            return 0
        command = args.command[1:] if args.command[:1] == ['--'] else args.command
        result = run([command], project=args.project, scratch_root=args.scratch_root, joined=args.joined,
                     keep=args.keep, preserve=args.preserve)
        print(json.dumps({key: result[key] for key in ('run_id', 'evidence', 'cleanup', 'logical_bytes_removed',
                         'scratch_bytes_remaining', 'free_c_before', 'free_c_after_cleanup', 'seconds', 'exit_code')}, ensure_ascii=False))
        return result['exit_code']
    except (OSError, ValueError) as exc:
        print(f'Refused: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
