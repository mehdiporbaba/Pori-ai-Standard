"""Bounded, local, read-only engineering-memory router and distillation planner."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import stat
import sys

INDEX_MAX = 16384
ACTIVE_MAX = 32
SOFT_ACTIVE = 24
NOTE_MAX = 1200
OUTPUT_MAX = 3072
READ_MAX = 3
DISCOVERY_MAX = 1024
ID = re.compile(r'[lp]-[a-z0-9][a-z0-9-]{0,39}\Z')
KEY = re.compile(r'[a-z0-9][a-z0-9_-]*(?:\.[a-z0-9][a-z0-9_-]*)+\Z')
SHA = re.compile(r'(?:[a-f0-9]{40}|[a-f0-9]{64})\Z')


def need(ok, message):
    if not ok:
        raise ValueError(message)


def packed(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')


def unique_pairs(pairs):
    obj = {}
    for key, value in pairs:
        need(key not in obj, 'duplicate JSON key')
        obj[key] = value
    return obj


def checked(path, directory=False):
    path = Path(path).absolute()
    for item in (*reversed(path.parents), path):
        info = item.lstat()
        need(not stat.S_ISLNK(info.st_mode) and not (getattr(info, 'st_file_attributes', 0) & 0x400), 'link/reparse refused')
    info = path.lstat()
    need(stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode) and info.st_nlink == 1, 'unexpected file type/link count')
    return path


def read_json(path, limit):
    with checked(path).open('rb') as stream:
        raw = stream.read(limit + 1)
    need(len(raw) <= limit, 'input byte limit exceeded')
    return json.loads(raw.decode('utf-8'), object_pairs_hook=unique_pairs, parse_constant=lambda _: need(False, 'nonfinite JSON value')), len(raw)


def fields(obj, keys):
    need(isinstance(obj, dict) and set(obj) == set(keys.split()), 'invalid object fields')


def key(value):
    need(isinstance(value, str) and len(value) <= 96 and KEY.fullmatch(value), 'use namespaced exact signal')
    return value


def ident(value):
    need(isinstance(value, str) and ID.fullmatch(value), 'invalid memory id')
    return value


def path_key(value):
    need(isinstance(value, str) and 0 < len(value) <= 180, 'invalid relative path')
    value = value.replace('\\', '/')
    need(not any(part in ('', '.', '..') for part in value.split('/')) and not any(c in value for c in ':*?[]\r\n\x00'), 'invalid relative path')
    return value


def brief(value, maximum):
    need(isinstance(value, str) and 0 < len(value.strip()) <= maximum and not any(c in value for c in '\r\n\x00'), 'invalid short text')


def route_key(route):
    need(isinstance(route, dict) and set(route) in ({'error'}, {'error', 'path'}, {'signal', 'path'}), 'route requires error or signal+path')
    tag = 'error' if 'error' in route else 'signal'
    return tag, key(route[tag]), path_key(route['path']) if 'path' in route else ''


def fingerprints(entry):
    return {entry['fingerprint'], *entry['aliases']}


def validate_entry(entry):
    fields(entry, 'id kind family fingerprint aliases critical routes review_by')
    ident(entry['id']); key(entry['family']); key(entry['fingerprint'])
    need(isinstance(entry['aliases'], list) and len(entry['aliases']) <= 8, 'alias count limit')
    for alias in entry['aliases']:
        key(alias)
    need(len(fingerprints(entry)) == 1 + len(entry['aliases']), 'duplicate cause fingerprint')
    need(entry['kind'] in ('lesson', 'principle') and entry['id'].startswith('l-' if entry['kind'] == 'lesson' else 'p-'), 'kind/id mismatch')
    need(type(entry['critical']) is bool, 'critical must be boolean')
    need(isinstance(entry['routes'], list) and 1 <= len(entry['routes']) <= 8, 'route count limit')
    routes = [route_key(r) for r in entry['routes']]
    need(len(set(routes)) == len(routes), 'duplicate route')
    need(isinstance(entry['review_by'], str) and date.fromisoformat(entry['review_by']).isoformat() == entry['review_by'], 'invalid review date')


def validate_index(index):
    fields(index, 'schema entries')
    need(type(index['schema']) is int and index['schema'] == 1, 'unsupported schema')
    need(isinstance(index['entries'], list) and len(index['entries']) <= ACTIVE_MAX, 'active count limit')
    for entry in index['entries']:
        validate_entry(entry)
    need(len({e['id'] for e in index['entries']}) == len(index['entries']), 'duplicate id')
    need(len(packed(index)) <= INDEX_MAX, 'index byte limit')


def validate_note(note, expected):
    fields(note, 'id rule cause guard exceptions evidence derived_from archive_ref')
    need(ident(note['id']) == expected, 'note id mismatch')
    for field, limit in [('rule', 500), ('cause', 200), ('guard', 200), ('exceptions', 200)]:
        brief(note[field], limit)
    need(isinstance(note['evidence'], list) and 1 <= len(note['evidence']) <= 4, 'evidence count limit')
    for item in note['evidence']:
        brief(item, 200)
    need(isinstance(note['derived_from'], list) and len(note['derived_from']) <= 4, 'lineage count limit')
    for item in note['derived_from']:
        ident(item)
    need(len(set(note['derived_from'])) == len(note['derived_from']), 'duplicate lineage')
    need((not note['derived_from'] and note['archive_ref'] is None) or (note['derived_from'] and isinstance(note['archive_ref'], str) and SHA.fullmatch(note['archive_ref'])), 'archive reference required for lineage')
    need(len(packed(note)) <= NOTE_MAX, 'note byte limit')


def load(project):
    store = checked(project, True) / 'engineering-memory'
    try:
        store.lstat()
    except FileNotFoundError:
        return store, {'schema': 1, 'entries': []}, 0
    checked(store, True)
    index, size = read_json(store / 'index.json', INDEX_MAX)
    validate_index(index)
    return store, index, size


def load_note(store, entry):
    note, _ = read_json(store / 'active' / (entry['id'] + '.json'), NOTE_MAX)
    validate_note(note, entry['id'])
    return note


def matches(entry, paths, signals, errors):
    scores = []
    for route in entry['routes']:
        mode, value, prefix = route_key(route)
        if value in (errors if mode == 'error' else signals) and (not prefix or any(p == prefix or p.startswith(prefix + '/') for p in paths)):
            scores.append((mode == 'error', len(prefix)))
    return max(scores) if scores else None


def discover(index, paths):
    need(1 <= len(paths) <= 8, 'one to eight relative paths required')
    paths = set(map(path_key, paths))
    clauses = {route_key(r) for e in index['entries'] for r in e['routes']}
    relevant = sorted((r for r in clauses if r[2] and any(p == r[2] or p.startswith(r[2] + '/') for p in paths)),
                      key=lambda r: (-len(r[2]), r))
    out = {'status': 'ok' if relevant else 'no_match', 'matches': len(relevant), 'read': 0, 'needs_narrowing': bool(relevant), 'selectors': []}
    for mode, value, prefix in relevant[:5]:
        out['selectors'].append({mode: value, 'path': prefix})
        if len(packed(out)) + 1 > DISCOVERY_MAX:
            out['selectors'].pop()
            break
    out['needs_narrowing'] = len(out['selectors']) < len(relevant)
    return out


def route(store, index, paths, signals, errors):
    need(all(len(v) <= 8 for v in (paths, signals, errors)), 'query selector limit')
    paths, signals, errors = set(map(path_key, paths)), set(map(key, signals)), set(map(key, errors))
    need(signals or errors, 'explicit signal or error required')
    need(not signals or paths or errors, 'signal needs a relative path')
    ranked = []
    for entry in index['entries']:
        score = matches(entry, paths, signals, errors)
        if score is not None:
            ranked.append((entry, score))
    ranked.sort(key=lambda pair: (-pair[0]['critical'], -pair[1][0], -pair[1][1], pair[0]['kind'] != 'principle', pair[0]['id']))
    out = {'status': 'ok' if ranked else 'no_match', 'matches': len(ranked), 'read': 0, 'needs_narrowing': bool(ranked), 'entries': []}
    for entry, _ in ranked[:READ_MAX]:
        note = load_note(store, entry)
        out['read'] += 1
        item = {'critical': entry['critical'], 'review_due': entry['review_by'] <= date.today().isoformat(), 'note': note}
        out['entries'].append(item)
        if len(packed(out)) + 1 > OUTPUT_MAX:
            out['entries'].pop()
            break
    out['needs_narrowing'] = len(out['entries']) < len(ranked)
    return out


def screen(index, size, candidate):
    fields(candidate, 'fingerprint family cause_verified reusable discoverability_gap repeat_count high_impact guard evidence')
    key(candidate['fingerprint']); key(candidate['family'])
    for field in ('cause_verified', 'reusable', 'discoverability_gap', 'high_impact'):
        need(type(candidate[field]) is bool, 'candidate flags must be boolean')
    need(type(candidate['repeat_count']) is int and candidate['repeat_count'] >= 0, 'invalid recurrence count')
    brief(candidate['guard'], 200); brief(candidate['evidence'], 200)
    if not (candidate['cause_verified'] and candidate['reusable'] and candidate['discoverability_gap'] and (candidate['repeat_count'] >= 2 or candidate['high_impact'])):
        return {'action': 'skip', 'writes': False}
    existing = [e['id'] for e in index['entries'] if candidate['fingerprint'] in fingerprints(e)]
    if existing:
        return {'action': 'reuse_or_update', 'ids': existing[:3], 'matches': len(existing), 'writes': False}
    if len(index['entries']) >= SOFT_ACTIVE or size * 5 >= INDEX_MAX * 4:
        return {'action': 'distill_first', 'writes': False}
    return {'action': 'prepare_reviewed_rule', 'writes': False}


def audit(store, index, size):
    entries = index['entries']
    total = sum(len(packed(load_note(store, e))) for e in entries)
    families, causes = {}, {}
    for e in entries:
        if not e['critical']:
            families.setdefault(e['family'], []).append(e['id'])
        for cause in fingerprints(e):
            causes.setdefault(cause, []).append(e['id'])
    groups = sorted(((family, sorted(ids)) for family, ids in families.items() if len(ids) >= 2), key=lambda x: (-len(x[1]), x[0]))
    duplicates = sorted((ids for ids in causes.values() if len(ids) >= 2), key=lambda x: (-len(x), x))
    due = sorted(e['id'] for e in entries if e['review_by'] <= date.today().isoformat())
    return {'active': len(entries), 'index_bytes': size, 'active_note_bytes': total, 'protected': sum(e['critical'] for e in entries), 'review_due': due[:3], 'review_due_count': len(due), 'duplicate_groups': [v[:4] for v in duplicates[:3]], 'duplicate_group_count': len(duplicates), 'merge_candidates': [{'family': f, 'ids': ids[:4], 'count': len(ids)} for f, ids in groups[:3]], 'maintenance_due': len(entries) >= SOFT_ACTIVE or size * 5 >= INDEX_MAX * 4 or bool(duplicates or due), 'writes': False}


def distill_check(store, index, proposal):
    fields(proposal, 'replaces entry note')
    ids = proposal['replaces']
    need(isinstance(ids, list) and 2 <= len(ids) <= 4, 'replace two to four rules')
    ids = list(map(ident, ids))
    need(len(set(ids)) == len(ids), 'duplicate replacement')
    old = [e for e in index['entries'] if e['id'] in ids]
    need(len(old) == len(ids) and all(not e['critical'] for e in old), 'missing or protected rule')
    entry, note = proposal['entry'], proposal['note']
    validate_entry(entry); validate_note(note, entry['id'])
    need(entry['kind'] == 'principle' and not entry['critical'] and all(e['family'] == entry['family'] for e in old), 'principle must consolidate one noncritical family')
    need(set(note['derived_from']) == set(ids), 'preserve exact lineage')
    need({route_key(r) for e in old for r in e['routes']} == {route_key(r) for r in entry['routes']}, 'routing coverage changed')
    remaining = [e for e in index['entries'] if e['id'] not in ids]
    old_causes = set().union(*(fingerprints(e) for e in old))
    need(fingerprints(entry) == old_causes | {entry['fingerprint']}, 'cause fingerprint coverage changed')
    need(all(not fingerprints(e) & fingerprints(entry) for e in remaining), 'principle duplicates existing fingerprint')
    after = {'schema': 1, 'entries': remaining + [entry]}
    validate_index(after)
    old_notes = sum(len(packed(load_note(store, e))) for e in old)
    new_note = len(packed(note))
    before_bytes, after_bytes = len(packed(index)) + old_notes, len(packed(after)) + new_note
    need(new_note < old_notes and after_bytes < before_bytes, 'no canonical byte reduction')
    return {'action': 'structure_ok_review_required', 'active_before': len(index['entries']), 'active_after': len(after['entries']), 'compared_bytes_before': before_bytes, 'compared_bytes_after': after_bytes, 'semantic_equivalence_verified': False, 'archive_ref_verified': False, 'writes': False}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, epilog="Official website: https://baranai.ir | Telegram: @porbaba (https://t.me/porbaba)")
    parser.add_argument('--project', type=Path, default=Path.cwd())
    sub = parser.add_subparsers(dest='command', required=True)
    query = sub.add_parser('route')
    for name in ('path', 'signal', 'error'):
        query.add_argument('--' + name, action='append', default=[])
    sub.add_parser('discover').add_argument('--path', action='append', required=True)
    sub.add_parser('audit')
    sub.add_parser('screen').add_argument('candidate', type=Path)
    sub.add_parser('distill-check').add_argument('proposal', type=Path)
    args = parser.parse_args(argv)
    try:
        store, index, size = load(args.project)
        if args.command == 'route':
            result = route(store, index, args.path, args.signal, args.error)
        elif args.command == 'discover':
            result = discover(index, args.path)
        elif args.command == 'audit':
            result = audit(store, index, size)
        elif args.command == 'screen':
            result = screen(index, size, read_json(args.candidate, 2048)[0])
        else:
            result = distill_check(store, index, read_json(args.proposal, 6144)[0])
        data = packed(result) + b'\n'
        need(len(data) <= OUTPUT_MAX, 'output byte limit exceeded')
        sys.stdout.buffer.write(data)
        return 0
    except (OSError, ValueError, TypeError, RecursionError, OverflowError) as exc:
        # Never echo exception text, paths or untrusted source content to the model.
        sys.stdout.buffer.write(packed({'status': 'refused', 'error_type': type(exc).__name__}) + b'\n')
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
