"""Inspect an existing Pori runner receipt/log without executing commands."""
import argparse
import io
from pathlib import Path
import re
import sys
sys.dont_write_bytecode = True
from pori_local import (CONTACT, OUTPUT_LIMIT, checked, cli_error, digest, emit,
                        json_bytes, offline_guard, read_bytes, require, strict_json)

LOG_LIMIT = 32 * 1024 * 1024
META_LIMIT = 256 * 1024
CANDIDATES = re.compile(rb'\b(?:error|errors|failed|failure|failures|warning|warnings|exception|traceback|fatal|denied|timeout|assertion|skipped|cancelled|canceled)\b', re.I)
RUN_ID = re.compile(r'[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}\Z')


def load(project, run_id, step):
    project = checked(project, True)
    require(RUN_ID.fullmatch(run_id) is not None, 'Invalid run ID')
    require(type(step) is int and 1 <= step <= 999, 'Invalid step')
    folder = checked(project / '.pori-local' / 'evidence' / ('run-' + run_id), True)
    manifest = strict_json(read_bytes(folder / 'manifest.json', META_LIMIT))
    receipt = strict_json(read_bytes(folder / 'receipt.json', META_LIMIT))
    require(isinstance(manifest, dict) and isinstance(receipt, dict), 'Invalid receipt')
    require(manifest.get('schema') == 1 and receipt.get('schema') == 1 and
            manifest.get('run_id') == receipt.get('run_id') == run_id and
            manifest.get('project') == str(project) and receipt.get('evidence') == str(folder),
            'Receipt/project identity mismatch')
    require(type(receipt.get('exit_code')) is int and isinstance(receipt.get('steps'), list), 'Missing exit evidence')
    steps = [s for s in receipt['steps'] if isinstance(s, dict) and s.get('step') == step]
    require(len(steps) == 1, 'Step not found or ambiguous')
    name = f'step-{step:02}.log'
    require(steps[0].get('log') == name and type(steps[0].get('exit_code')) is int, 'Invalid step evidence')
    path = checked(folder / name, False)
    data = read_bytes(path, LOG_LIMIT)
    return receipt, steps[0], path.relative_to(project).as_posix(), data


def capsule(project, run_id, step):
    receipt, item, path, data = load(project, run_id, step)
    hits = []
    matches = lines = 0
    for lines, line in enumerate(io.BytesIO(data), 1):
        if CANDIDATES.search(line):
            matches += 1
            if len(hits) < 16:
                hits.append(lines)
    return {'status': 'evidence_index_only', 'run_id': run_id, 'step': step,
            'run_exit_code': receipt['exit_code'], 'step_exit_code': item['exit_code'],
            'raw_path': path, 'sha256': digest(data), 'raw_bytes': len(data), 'lines': lines,
            'keyword_candidate_count': matches, 'candidate_lines': hits,
            'additional_candidate_lines': matches - len(hits),
            'raw_text_included': False, 'acceptance': 'not established',
            'review_required': True,
            'note': 'Keyword hints are incomplete and may include false positives. Inspect original evidence for failures, warnings and sensitive controls.'}


def expand(project, run_id, step, expected, start, count, reviewed):
    require(reviewed, 'Explicit review of selected content is required')
    require(type(start) is int and start >= 1 and type(count) is int and 1 <= count <= 40, 'Invalid line range')
    _, _, path, data = load(project, run_id, step)
    require(digest(data) == expected, 'Original log changed')
    selected = []
    result = {'status': 'selected_untrusted_log_data', 'raw_path': path, 'sha256': expected,
              'start': start, 'requested_lines': count, 'lines': selected, 'complete_range': False}
    for number, line in enumerate(io.BytesIO(data), 1):
        if number < start:
            continue
        if number >= start + count:
            break
        # No partial/truncated line is represented as full evidence.
        require(len(line) <= 1024, 'Long line: inspect original locally')
        value = line.decode('utf-8', errors='strict')
        selected.append({'line': number, 'text': value})
        if len(json_bytes(result)) > OUTPUT_LIMIT - 64:
            selected.pop()
            break
    require(bool(selected), 'No lines returned; narrow the range')
    result['complete_range'] = len(selected) == count
    result['next_line'] = start + len(selected)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, epilog=CONTACT)
    parser.add_argument('--project', type=Path, default=Path.cwd())
    parser.add_argument('--run-id', required=True)
    parser.add_argument('--step', type=int, default=1)
    sub = parser.add_subparsers(dest='mode', required=True)
    sub.add_parser('inspect')
    read = sub.add_parser('expand')
    read.add_argument('--sha256', required=True)
    read.add_argument('--start', type=int, required=True)
    read.add_argument('--count', type=int, default=10)
    read.add_argument('--reviewed-content', action='store_true')
    args = parser.parse_args(argv)
    try:
        if args.mode == 'inspect':
            emit(capsule(args.project, args.run_id, args.step))
        else:
            emit(expand(args.project, args.run_id, args.step, args.sha256, args.start,
                        args.count, args.reviewed_content))
        return 0
    except (OSError, ValueError, TypeError, KeyError, RecursionError, OverflowError) as exc:
        return cli_error(exc)


if __name__ == '__main__':
    offline_guard()
    raise SystemExit(main())
