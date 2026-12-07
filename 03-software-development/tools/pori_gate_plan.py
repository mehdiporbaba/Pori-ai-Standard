"""Advisory gate planner using reviewed local Git-derived evidence, never running gates."""
import fnmatch
import json
from pathlib import Path
import re
import sys
sys.dont_write_bytecode = True
from pori_local import checked, digest, json_bytes, read_bytes, relpath, require, strict_json
from pori_efficiency_common import HEAD, SHA, Parser, cli

GATES = ('FAST', 'MODULE', 'INTEGRATION', 'PACKAGE', 'FINAL')


def read_object(path):
    obj = strict_json(read_bytes(path, 128 * 1024))
    require(isinstance(obj, dict), 'Expected JSON object')
    return obj


def porcelain_paths(raw):
    """Git status --porcelain=v1 -z; include both rename/copy paths."""
    require(not raw or raw.endswith(b'\x00'), 'Expected complete NUL-delimited status')
    records = raw.split(b'\x00')[:-1] if raw else []
    paths, uncertain = set(), False
    i = 0
    while i < len(records):
        entry = records[i]; i += 1
        require(len(entry) > 3 and entry[2:3] == b' ', 'Invalid porcelain v1 record')
        status = entry[:2].decode('ascii')
        require(status == '??' or (all(c in ' MTADRCU' for c in status) and status != '  '), 'Unsupported status')
        paths.add(relpath(entry[3:].decode('utf-8')).as_posix())
        if 'R' in status or 'C' in status:
            require(i < len(records), 'Missing rename/copy source')
            paths.add(relpath(records[i].decode('utf-8')).as_posix()); i += 1
        uncertain |= 'U' in status or status in ('AA', 'DD') or 'D' in status or 'R' in status
        require(len(paths) <= 512, 'Too many changes; review integration manually')
    return sorted(paths), uncertain


def plan(project, policy_file, snapshot_file, requested, milestone=False, prior_file=None):
    project = checked(project, True)
    policy, snap = read_object(policy_file), read_object(snapshot_file)
    require(policy.get('schema') == 1 and policy.get('reviewed') is True, 'Reviewed project policy required')
    require(snap.get('schema') == 1 and snap.get('reviewed') is True, 'Reviewed Git-derived snapshot required')
    require(type(snap.get('complete')) is bool and type(snap.get('uncertain')) is bool, 'Explicit scope flags required')
    head = snap.get('head'); diff = snap.get('diff_sha256'); env = snap.get('environment_sha256')
    require(isinstance(head, str) and HEAD.fullmatch(head) and all(isinstance(s, str) and SHA.fullmatch(s) for s in (diff, env)), 'Invalid identity hashes')
    paths = snap.get('paths')
    require(isinstance(paths, list) and len(paths) <= 512, 'Invalid paths')
    paths = sorted({relpath(p).as_posix() for p in paths})
    rules = policy.get('rules')
    require(isinstance(rules, list) and 0 < len(rules) <= 128, 'Invalid rules')
    for r in rules:
        require(isinstance(r, dict) and set(r) == {'glob', 'gate'} and r['gate'] in GATES, 'Invalid rule')
        g = r['glob']
        require(isinstance(g, str) and 0 < len(g) <= 256 and not g.startswith('/') and '\\' not in g and ':' not in g and '..' not in g.split('/') and not any(ord(c) < 32 for c in g), 'Invalid policy glob')
    require(requested is None or requested in GATES, 'Invalid requested gate')
    floor = 0 if snap['complete'] and not snap['uncertain'] and paths else 2
    unmatched = 0
    for path in paths:
        matched = [GATES.index(r['gate']) for r in rules if fnmatch.fnmatchcase(path, r['glob'])]
        if not matched:
            unmatched += 1
        floor = max(floor, max(matched, default=2))
    if milestone:
        floor = max(floor, 3)
    recommended = GATES[floor]
    actual_request = requested or recommended
    fingerprint = digest(json.dumps({'schema': 1, 'project': str(project), 'head': head, 'diff': diff, 'environment': env,
                                     'policy': policy, 'paths': paths, 'complete': snap['complete'], 'uncertain': snap['uncertain'],
                                     'milestone': milestone, 'request': actual_request}, sort_keys=True, ensure_ascii=True, separators=(',', ':')).encode('ascii'))
    previous = read_object(prior_file) if prior_file else None
    repeat = bool(previous and previous.get('schema') == 1 and previous.get('request_fingerprint') == fingerprint)
    return {'schema': 1, 'status': 'advice_only', 'request_fingerprint': fingerprint, 'changed_path_count': len(paths),
            'unmatched_path_count': unmatched, 'snapshot_complete_attested': snap['complete'],
            'snapshot_uncertain': snap['uncertain'], 'recommended_minimum': recommended, 'requested': actual_request,
            'below_recommended_minimum': GATES.index(actual_request) < floor,
            'package_or_final_needs_milestone_review': actual_request in ('PACKAGE', 'FINAL') and not milestone,
            'same_prior_request_fingerprint': repeat, 'repeat_is_not_test_or_build_evidence': True,
            'git_snapshot_freshness_verified': False, 'acceptance': 'not established', 'automatic_skip': False}


def main():
    p = Parser(description=__doc__)
    sub = p.add_subparsers(dest='mode', required=True)
    s = sub.add_parser('paths'); s.add_argument('porcelain', type=Path); s.add_argument('--reviewed-content', action='store_true')
    g = sub.add_parser('plan'); g.add_argument('--project', type=Path, default=Path.cwd()); g.add_argument('--policy', type=Path, required=True)
    g.add_argument('--snapshot', type=Path, required=True); g.add_argument('--requested', choices=GATES); g.add_argument('--milestone', action='store_true'); g.add_argument('--prior', type=Path)
    a = p.parse_args()
    if a.mode == 'paths':
        require(a.reviewed_content, 'Review source paths before displaying them')
        paths, uncertain = porcelain_paths(read_bytes(a.porcelain, 128 * 1024))
        return {'paths': paths, 'uncertain': uncertain, 'complete': False, 'note': 'Status paths only; attest full snapshot and fingerprints separately.'}
    return plan(a.project, a.policy, a.snapshot, a.requested, a.milestone, a.prior)


if __name__ == '__main__':
    raise SystemExit(cli(main))
