"""Measure explicitly selected project instruction files without printing their text."""
from collections import Counter
from pathlib import Path
import re
import sys
sys.dont_write_bytecode = True
from pori_local import checked, digest, read_bytes, relpath, require
from pori_efficiency_common import HEAD, Parser, cli

BUDGET = {'AGENTS.md': 4096, 'AGENTS.override.md': 4096, 'CURRENT_STATE.md': 2048, 'RUN_STATE.md': 2048,
          'SKILL.md': 4096, 'ROADMAP.md': 8192, 'TEST_GATES.md': 4096, 'CI_POLICY.md': 4096}


def measure(project, files, reviewed, expected_head=None):
    project = checked(project, True)
    require(reviewed and 1 <= len(files) <= 16, 'Explicit reviewed files required')
    require(expected_head is None or HEAD.fullmatch(expected_head), 'Invalid expected HEAD')
    paths = sorted({relpath(name).as_posix() for name in files})
    rows, repeats = [], Counter()
    total = skill_metadata = unknown_metadata = 0
    for name in paths:
        p = relpath(name)
        require(p.name in BUDGET, 'Unsupported instruction file')
        raw = read_bytes(project / p, 64 * 1024)
        total += len(raw)
        require(total <= 256 * 1024, 'Read budget exceeded')
        text = raw.decode('utf-8-sig'); ls = text.splitlines()
        require('\x00' not in text, 'Binary instruction file')
        for line in ls:
            norm = ' '.join(line.lstrip(' -+*\t').split()).casefold()
            if len(norm) >= 30:
                repeats[digest(norm.encode('utf-8'))] += 1
        row = {'path': name, 'bytes': len(raw), 'suggested_budget_bytes': BUDGET[p.name], 'over_budget': len(raw) > BUDGET[p.name]}
        if p.name == 'SKILL.md':
            header = []
            if ls and ls[0] == '---' and '---' in ls[1:]:
                header = ls[1:ls[1:].index('---')+1]
            fields = [line for line in header if re.match(r'^(name|description):\s+\S', line)]
            simple = len(fields) == 2 and {line.split(':',1)[0] for line in fields} == {'name','description'} and len(header) == 2 and all(line.split(':',1)[1].strip() not in ('|','>','|-','>-') for line in fields)
            val = sum(len(line.encode('utf-8')) for line in fields) + len(name.encode('utf-8')) if simple else None
            row['metadata_approx_bytes'] = val
            if val is None: unknown_metadata += 1
            else: skill_metadata += val
        if p.name in ('CURRENT_STATE.md', 'RUN_STATE.md') and expected_head:
            hashes = set(h for line in ls if re.search(r'\bHEAD\b', line) for h in re.findall(r'(?<![a-f0-9])(?:[a-f0-9]{64}|[a-f0-9]{40})(?![a-f0-9])', line))
            row['head_hint'] = 'match' if hashes == {expected_head} else 'mismatch' if len(hashes) == 1 else 'unknown_or_ambiguous'
        rows.append(row)
    return {'status': 'inspection_only', 'files': rows, 'total_selected_bytes': total,
            'known_simple_skill_metadata_approx_bytes': skill_metadata, 'unknown_skill_metadata_count': unknown_metadata,
            'exact_normalized_repeated_line_groups': sum(v > 1 for v in repeats.values()),
            'extra_line_occurrences': sum(v-1 for v in repeats.values() if v > 1),
            'token_count': None, 'budgets_are_local_suggestions': True, 'automatic_edits': False}


def main():
    p = Parser(description=__doc__); p.add_argument('--project', type=Path, default=Path.cwd()); p.add_argument('--file', action='append', required=True)
    p.add_argument('--reviewed-files', action='store_true'); p.add_argument('--expected-head'); a = p.parse_args()
    return measure(a.project, a.file, a.reviewed_files, a.expected_head)


if __name__ == '__main__':
    raise SystemExit(cli(main))
