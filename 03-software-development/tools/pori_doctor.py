"""Read-only, on-demand Pori installation and local path diagnostics."""
import argparse
import os
from pathlib import Path
import shutil
import sys
sys.dont_write_bytecode = True
from pori_local import CONTACT, checked, cli_error, emit, offline_guard, read_bytes

TOOLS = ('pori_run.py', 'pori_gate.py', 'ci_triage.py', 'pori_local.py', 'pori_capsule.py', 'pori_index.py', 'pori_doctor.py')


def status(path, directory=None):
    try:
        checked(path, directory)
        return 'present'
    except FileNotFoundError:
        return 'missing'
    except (OSError, ValueError):
        return 'unsafe_or_inaccessible'


def disk(path):
    try:
        return shutil.disk_usage(checked(path, True)).free
    except (OSError, ValueError):
        return None


def inspect(project, scratch=None, codex_executable=None):
    project = checked(project, True)
    source = project / '03-software-development' / 'tools'
    installed = project / 'tools' / 'pori-standard'
    layout = 'source' if status(source, True) == 'present' else 'installed'
    root = source if layout == 'source' else installed
    local = project / '.pori-local'
    try:
        rules = read_bytes(project / '.gitignore', 64 * 1024).decode('utf-8-sig').splitlines()
        ignore = 'literal_rule_present' if any(r.strip() in ('/.pori-local/', '.pori-local/') for r in rules) else 'literal_rule_missing'
    except (OSError, ValueError, UnicodeError):
        ignore = 'unknown'
    tool_states = {tool: status(root / tool, False) for tool in TOOLS}
    scratch_status = status(scratch, True) if scratch is not None else 'not_requested'
    scratch_free = disk(scratch) if scratch_status == 'present' else None
    version = None
    version_file = project / ('03-software-development/VERSION' if layout == 'source' else '.pori-standard/standard-version.txt')
    try:
        candidate = read_bytes(version_file, 64).decode('ascii').strip()
        if candidate and all(c.isdigit() or c in '.-rc' for c in candidate):
            version = candidate
    except (OSError, ValueError, UnicodeError):
        pass
    return {'status': 'observed_only', 'layout': layout, 'platform': sys.platform,
            'python': '.'.join(map(str, sys.version_info[:3])), 'python_supported': sys.version_info >= (3, 11),
            'standard_version': version, 'tools': tool_states, 'local_store': status(local, True),
            'ignore_rule': ignore, 'git_ignore_and_tracking_verified': False,
            'evidence_dir': status(local / 'evidence', True), 'index_cache': status(local / 'code-index.json', False),
            'project_free_bytes': disk(project), 'scratch': scratch_status, 'scratch_free_bytes': scratch_free,
            'project_file_identity_available': bool(project.lstat().st_ino),
            'project_access_hint': os.access(project, os.W_OK), 'actual_write_test': 'not_run',
            'codex_executable': status(codex_executable, False) if codex_executable is not None else 'not_requested',
            'codex_version': None, 'codex_config': status(project / '.codex' / 'config.toml', False),
            'codex_hooks': status(project / '.codex' / 'hooks.json', False),
            'hook_trust': 'unknown', 'hook_execution': 'unknown', 'network': 'not_probed',
            'runtime_validation': 'not_established', 'fix_applied': False,
            'note': 'No configuration content, credentials, global settings, or transcripts read; no external process or network probe. Presence is not trust or successful execution.'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, epilog=CONTACT)
    parser.add_argument('--project', type=Path, default=Path.cwd())
    parser.add_argument('--scratch', type=Path)
    parser.add_argument('--codex-executable', type=Path)
    args = parser.parse_args(argv)
    try:
        emit(inspect(args.project, args.scratch, args.codex_executable))
        return 0
    except (OSError, ValueError, TypeError, RecursionError, OverflowError) as exc:
        return cli_error(exc)


if __name__ == '__main__':
    offline_guard()
    raise SystemExit(main())
