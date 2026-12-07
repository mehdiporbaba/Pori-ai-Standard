"""Streaming, receipt-scoped diagnostic hints; original logs stay unchanged."""
from collections import deque
import hashlib
from pathlib import Path
import re
import sys
sys.dont_write_bytecode = True
from pori_local import OUTPUT_LIMIT, checked, json_bytes, read_bytes, require, strict_json
from pori_efficiency_common import MIB, SHA, Parser, cli, lines, stream_file

RUN_ID = re.compile(r'[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}\Z')
COMMON = re.compile(rb'\b(?:error|errors|failed|failure|exception|traceback|fatal|denied|timeout|assertion)\b', re.I)
WARNING = re.compile(rb'\b(?:warning|warnings|skipped|cancelled|canceled)\b', re.I)
PROFILES = {'python': rb'Traceback \(most recent call last\)|\b(?:\w+Error|\w+Exception):|^FAILED\b',
            'node': rb'npm ERR!|npm error|UnhandledPromiseRejection|ERR_[A-Z_]+',
            'typescript': rb'\berror TS\d+\b', 'electron': rb'ERR_ELECTRON|electron-builder.*error|\bERR_[A-Z_]+',
            'powershell': rb'CategoryInfo\s*:|FullyQualifiedErrorId\s*:|ParserError\s*:'}
COMPILED = {k: re.compile(v, re.I) for k, v in PROFILES.items()}


def log_path(project, run_id, step):
    project = checked(project, True)
    require(RUN_ID.fullmatch(run_id) and type(step) is int and 1 <= step <= 999, 'Invalid run or step')
    folder = checked(project / '.pori-local' / 'evidence' / ('run-' + run_id), True)
    m = strict_json(read_bytes(folder / 'manifest.json', 256 * 1024))
    r = strict_json(read_bytes(folder / 'receipt.json', 256 * 1024))
    require(isinstance(m, dict) and isinstance(r, dict) and m.get('schema') == r.get('schema') == 1 and m.get('run_id') == r.get('run_id') == run_id and m.get('project') == str(project) and r.get('evidence') == str(folder), 'Receipt identity mismatch')
    require(type(r.get('exit_code')) is int and isinstance(r.get('steps'), list), 'Missing exit evidence')
    name = f'step-{step:02}.log'
    found = [s for s in r['steps'] if isinstance(s, dict) and s.get('step') == step]
    require(len(found) == 1 and found[0].get('log') == name and type(found[0].get('exit_code')) is int, 'Invalid step evidence')
    return folder / name, r['exit_code'], found[0]['exit_code']


def inspect(project, run_id, step, profile='auto', selection=None):
    require(profile == 'auto' or profile in COMPILED, 'Invalid diagnostic profile')
    path, run_exit, step_exit = log_path(project, run_id, step)
    patterns = list(COMPILED.values()) if profile == 'auto' else [COMPILED[profile]]
    first, last, warn_first, warn_last = [], deque(maxlen=6), [], deque(maxlen=2)
    severe = warning = number = 0
    hasher = hashlib.sha256()
    picked = []
    result = {'status': 'selected_untrusted_log_data', 'sha256': selection[0] if selection else None,
              'lines': picked, 'requested_lines': selection[2] if selection else 0}
    if selection:
        expected, start, count, reviewed = selection
        require(reviewed and SHA.fullmatch(expected) and type(start) is int and start >= 1 and type(count) is int and 1 <= count <= 40, 'Invalid reviewed selection')
    output_full = False
    with stream_file(path, 512 * MIB) as (f, size):
        for number, line in lines(f, size, 256 * 1024, 4000000):
            hasher.update(line)
            if selection:
                if not output_full and start <= number < start + count:
                    require(len(line) <= 1024, 'Long line: inspect locally')
                    picked.append({'line': number, 'text': line.decode('utf-8')})
                    if len(json_bytes(result)) > OUTPUT_LIMIT - 256:
                        picked.pop(); output_full = True
            elif COMMON.search(line) or any(p.search(line) for p in patterns):
                severe += 1
                if len(first) < 6: first.append(number)
                last.append(number)
            elif WARNING.search(line):
                warning += 1
                if len(warn_first) < 2: warn_first.append(number)
                warn_last.append(number)
    sha = hasher.hexdigest()
    if selection:
        require(sha == expected and picked, 'Changed log or empty selection')
        next_line = start + len(picked)
        result.update({'complete_range': len(picked) == count, 'next_line': next_line if next_line <= number else None,
                       'eof': next_line > number, 'start': start})
        return result
    candidates = sorted(set(first + list(last) + warn_first + list(warn_last)))
    return {'status': 'diagnostic_hints_only', 'profile': profile, 'run_id': run_id, 'step': step, 'run_exit_code': run_exit,
            'step_exit_code': step_exit, 'sha256': sha, 'raw_bytes': size, 'lines': number, 'failure_like_count': severe,
            'warning_like_count': warning, 'first_failure_like': first[0] if first else None,
            'last_failure_like': last[-1] if last else None, 'candidate_lines': candidates,
            'omitted_candidate_lines': severe + warning - len(candidates), 'raw_text_included': False,
            'acceptance': 'not established', 'note': 'Pattern hints, not confirmed root causes. Review original evidence.'}


def main():
    p = Parser(description=__doc__); p.add_argument('--project', type=Path, default=Path.cwd()); p.add_argument('--run-id', required=True); p.add_argument('--step', type=int, default=1)
    sub = p.add_subparsers(dest='mode', required=True)
    i = sub.add_parser('inspect'); i.add_argument('--profile', choices=('auto', *PROFILES), default='auto')
    e = sub.add_parser('expand'); e.add_argument('--sha256', required=True); e.add_argument('--start', type=int, required=True); e.add_argument('--count', type=int, default=10); e.add_argument('--reviewed-content', action='store_true')
    a = p.parse_args()
    return inspect(a.project, a.run_id, a.step, a.profile) if a.mode == 'inspect' else inspect(a.project, a.run_id, a.step, selection=(a.sha256, a.start, a.count, a.reviewed_content))


if __name__ == '__main__':
    raise SystemExit(cli(main))
