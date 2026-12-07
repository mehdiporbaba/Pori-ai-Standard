import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'memory.py'
spec = importlib.util.spec_from_file_location('adaptive_memory', SCRIPT)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def entry(i, *, family='build.countertest', routes=None, critical=False, due='2099-01-01', fingerprint=None, kind='lesson'):
    return {'id': ('l-' if kind == 'lesson' else 'p-') + str(i), 'kind': kind,
            'family': family, 'fingerprint': fingerprint or family + '.cause-' + str(i),
            'aliases': [], 'critical': critical, 'routes': routes or [{'signal': family, 'path': 'src/mod' + str(i)}], 'review_by': due}


def note(e, *, long=False):
    return {'id': e['id'], 'rule': 'R' * 480 if long else 'Use a disposable fixture.',
            'cause': 'C' * 180 if long else 'Avoid modifying original inputs.',
            'guard': 'G' * 180 if long else 'tests/test_guard.py',
            'exceptions': 'E' * 180 if long else 'Preserve required checks.',
            'evidence': ['Synthetic commit and test locator.'], 'derived_from': [], 'archive_ref': None}


def candidate(e, **overrides):
    return dict({'fingerprint': e['fingerprint'], 'family': e['family'], 'cause_verified': True,
                 'reusable': True, 'discoverability_gap': True, 'repeat_count': 2,
                 'high_impact': False, 'guard': 'tests/test_guard.py', 'evidence': 'Synthetic verified locator.'}, **overrides)


class MemoryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name).resolve() / 'project'
        self.project.mkdir()
        self.store = self.project / 'engineering-memory'
        self.index = {'schema': 1, 'entries': []}

    def write(self, entries, *, long=False):
        (self.store / 'active').mkdir(parents=True, exist_ok=True)
        self.index = {'schema': 1, 'entries': entries}
        (self.store / 'index.json').write_bytes(m.packed(self.index))
        for e in entries:
            (self.store / 'active' / (e['id'] + '.json')).write_bytes(m.packed(note(e, long=long)))

    def query(self, paths=(), signals=(), errors=()):
        store, index, _ = m.load(self.project)
        return m.route(store, index, paths, signals, errors)

    def proposal(self, old, **overrides):
        p = entry('shared', kind='principle', routes=[r for e in old for r in e['routes']])
        p['aliases'] = sorted(set().union(*(m.fingerprints(e) for e in old)) - {p['fingerprint']})
        n = note(p)
        n.update(derived_from=[e['id'] for e in old], archive_ref='a' * 40)
        return dict({'replaces': [e['id'] for e in old], 'entry': p, 'note': n}, **overrides)

    def test_missing_store_does_not_create_files(self):
        self.assertEqual(self.query(errors=['ci.manifest-unknown'])['status'], 'no_match')
        self.assertFalse(self.store.exists())

    def test_exact_signal_and_segment_path_only(self):
        e = entry(1, routes=[{'signal': 'build.countertest', 'path': 'src/module'}])
        self.write([e])
        self.assertEqual(self.query(['src/module/test.py'], ['build.countertest'])['matches'], 1)
        self.assertEqual(self.query(['src\\module\\test.py'], ['build.countertest'])['matches'], 1)
        self.assertEqual(self.query(['src/module2/test.py'], ['build.countertest'])['matches'], 0)
        self.assertEqual(self.query(['src/module/test.py'], ['build.other'])['matches'], 0)
        with self.assertRaises(ValueError):
            self.query(['src/module/test.py'], ['test'])
        with self.assertRaises(ValueError):
            self.query(['src/module/test.py'])
        with self.assertRaises(ValueError):
            self.query(signals=['build.countertest'])

    def test_discovery_only_returns_scoped_selectors_without_opening_notes(self):
        self.write([entry(1), entry(2)])
        (self.store / 'active/l-1.json').write_text('INVALID DO NOT READ')
        with patch.object(m, 'load_note', side_effect=AssertionError('unexpected note read')):
            result = m.discover(self.index, ['src/mod1/test.py'])
        self.assertEqual(result['selectors'], [{'signal': 'build.countertest', 'path': 'src/mod1'}])
        self.assertEqual(result['read'], 0)
        self.assertEqual(m.discover(self.index, ['src/mod12/test.py'])['matches'], 0)
        self.assertLessEqual(len(m.packed(result)) + 1, m.DISCOVERY_MAX)

    def test_discovery_overflow_is_bounded(self):
        routes = [{'signal': 'build.topic-' + str(i) + 'x' * 65, 'path': 'src/' + 'a' * 150} for i in range(8)]
        e = entry(1, routes=routes)
        self.write([e])
        result = m.discover(self.index, ['src/' + 'a' * 150 + '/x'])
        self.assertTrue(result['needs_narrowing'])
        self.assertEqual(result['matches'], 8)
        self.assertLessEqual(len(m.packed(result)) + 1, m.DISCOVERY_MAX)

    def test_exact_error_with_optional_path(self):
        a = entry(1, routes=[{'error': 'ci.manifest-unknown'}])
        b = entry(2, routes=[{'error': 'ci.manifest-unknown', 'path': 'deploy/ci'}])
        self.write([a, b])
        self.assertEqual(self.query(errors=['ci.manifest-unknown'])['matches'], 1)
        result = self.query(['deploy/ci/job.yml'], errors=['ci.manifest-unknown'])
        self.assertEqual(result['matches'], 2)
        self.assertEqual(result['entries'][0]['note']['id'], 'l-2')
        self.assertEqual(self.query(errors=['ci.manifest-unknown-extra'])['matches'], 0)

    def test_unrelated_note_never_opened(self):
        self.write([entry(1), entry(2)])
        (self.store / 'active/l-2.json').write_text('INVALID DO NOT READ')
        result = self.query(['src/mod1/a.py'], ['build.countertest'])
        self.assertEqual(result['read'], 1)
        self.assertEqual(result['entries'][0]['note']['id'], 'l-1')
        self.assertEqual(self.query(['src/elsewhere.py'], ['build.countertest'])['read'], 0)

    def test_top_three_and_byte_budget_with_overflow(self):
        entries = [entry(i, critical=(i == 5), routes=[{'error': 'ci.repeat'}]) for i in range(6)]
        self.write(entries, long=True)
        with patch.object(m, 'load_note', wraps=m.load_note) as read:
            result = self.query(errors=['ci.repeat'])
        self.assertEqual(result['matches'], 6)
        self.assertLessEqual(read.call_count, 3)
        self.assertLessEqual(len(m.packed(result)) + 1, m.OUTPUT_MAX)
        self.assertTrue(result['needs_narrowing'])
        self.assertTrue(result['entries'][0]['critical'])
        self.assertEqual(result['entries'][0]['note']['id'], 'l-5')

    def test_review_due_is_not_silently_removed(self):
        self.write([entry(1, due='2000-01-01')])
        result = self.query(['src/mod1/a.py'], ['build.countertest'])
        self.assertTrue(result['entries'][0]['review_due'])

    def test_project_scope_and_no_cross_project_fallback(self):
        self.write([entry(1)])
        other = self.project.parent / 'other'
        other.mkdir()
        store, index, _ = m.load(other)
        self.assertEqual(m.route(store, index, ['src/mod1/a.py'], ['build.countertest'], [])['matches'], 0)
        self.assertFalse((other / 'engineering-memory').exists())

    def test_screen_skips_routine_unverified_or_existing_guard(self):
        e = entry(1)
        for override in ({'repeat_count': 1}, {'cause_verified': False}, {'reusable': False}, {'discoverability_gap': False}):
            with self.subTest(override=override):
                self.assertEqual(m.screen(self.index, 0, candidate(e, **override))['action'], 'skip')
        self.assertEqual(m.screen(self.index, 0, candidate(e, repeat_count=1, high_impact=True))['action'], 'prepare_reviewed_rule')

    def test_duplicate_fingerprint_reuses_existing(self):
        e = entry(1)
        self.write([e])
        result = m.screen(self.index, 100, candidate(e))
        self.assertEqual(result['action'], 'reuse_or_update')
        self.assertEqual(result['ids'], ['l-1'])
        self.assertFalse(result['writes'])

    def test_soft_caps_trigger_distill_and_hard_cap_refuses(self):
        entries = [entry(i) for i in range(m.SOFT_ACTIVE)]
        self.assertEqual(m.screen({'schema': 1, 'entries': entries}, 100, candidate(entry(99)))['action'], 'distill_first')
        self.assertEqual(m.screen(self.index, 14000, candidate(entry(99)))['action'], 'distill_first')
        with self.assertRaises(ValueError):
            m.validate_index({'schema': 1, 'entries': [entry(i) for i in range(33)]})

    def test_audit_reports_ids_only_and_protected_records(self):
        self.write([entry(1, due='2000-01-01'), entry(2), entry(3, critical=True)])
        result = m.audit(self.store, self.index, 100)
        self.assertEqual(result['protected'], 1)
        self.assertEqual(result['review_due_count'], 1)
        self.assertEqual(result['merge_candidates'][0]['ids'], ['l-1', 'l-2'])
        self.assertNotIn('Use a disposable fixture', str(result))
        self.assertTrue(result['maintenance_due'])

    def test_distillation_reduces_records_and_canonical_bytes_without_write(self):
        old = [entry(1), entry(2)]
        self.write(old)
        snapshot = {p: p.read_bytes() for p in self.store.rglob('*.json')}
        result = m.distill_check(self.store, self.index, self.proposal(old))
        self.assertEqual((result['active_before'], result['active_after']), (2, 1))
        self.assertLess(result['compared_bytes_after'], result['compared_bytes_before'])
        self.assertFalse(result['semantic_equivalence_verified'])
        self.assertFalse(result['archive_ref_verified'])
        self.assertEqual(snapshot, {p: p.read_bytes() for p in self.store.rglob('*.json')})

    def test_distilled_principle_matches_old_fingerprints_and_old_routes(self):
        old = [entry(1), entry(2)]
        self.write(old)
        proposal = self.proposal(old)
        m.distill_check(self.store, self.index, proposal)
        new_index = {'schema': 1, 'entries': [proposal['entry']]}
        for e in old:
            result = m.screen(new_index, 500, candidate(e))
            self.assertEqual(result['action'], 'reuse_or_update')
            self.assertEqual(result['ids'], ['p-shared'])
        self.write([proposal['entry']])
        (self.store / 'active/p-shared.json').write_bytes(m.packed(proposal['note']))
        for path in ('src/mod1/test.py', 'src/mod2/test.py'):
            self.assertEqual(self.query([path], ['build.countertest'])['entries'][0]['note']['id'], 'p-shared')

    def test_distill_refuses_dropped_or_fabricated_fingerprints(self):
        old = [entry(1), entry(2)]
        self.write(old)
        for aliases in ([old[0]['fingerprint']], [old[0]['fingerprint'], old[1]['fingerprint'], 'unrelated.new-cause']):
            proposal = self.proposal(old)
            proposal['entry']['aliases'] = aliases
            with self.subTest(aliases=aliases), self.assertRaises(ValueError):
                m.distill_check(self.store, self.index, proposal)

    def test_distill_refuses_dropped_or_broadened_selectors(self):
        old = [entry(1), entry(2)]
        self.write(old)
        for routes in ([old[0]['routes'][0]], [{'signal': 'build.countertest', 'path': 'src'}]):
            proposal = self.proposal(old)
            proposal['entry']['routes'] = routes
            with self.subTest(routes=routes), self.assertRaises(ValueError):
                m.distill_check(self.store, self.index, proposal)

    def test_distill_refuses_protected_or_mixed_family(self):
        for other in (entry(2, critical=True), entry(2, family='db.migration')):
            old = [entry(1), other]
            self.write(old)
            with self.subTest(other=other), self.assertRaises(ValueError):
                m.distill_check(self.store, self.index, self.proposal(old))

    def test_distill_refuses_missing_lineage_and_larger_notes(self):
        old = [entry(1), entry(2)]
        self.write(old)
        proposal = self.proposal(old)
        proposal['note']['derived_from'] = ['l-1']
        with self.assertRaises(ValueError):
            m.distill_check(self.store, self.index, proposal)
        proposal = self.proposal(old)
        proposal['note'].update(rule='R' * 480, cause='C' * 180, guard='G' * 180, exceptions='E' * 180)
        with self.assertRaises(ValueError):
            m.distill_check(self.store, self.index, proposal)

    def test_invalid_store_input_and_path_traversal_refused(self):
        e = entry(1)
        e['id'] = '../other'
        with self.assertRaises(ValueError):
            m.validate_index({'schema': 1, 'entries': [e]})
        self.write([entry(1)])
        with self.assertRaises(ValueError):
            self.query(['../outside'], ['build.countertest'])
        (self.store / 'index.json').write_bytes(b'x' * (m.INDEX_MAX + 1))
        with self.assertRaises(ValueError):
            m.load(self.project)
        (self.store / 'index.json').write_text('{"schema":1,"schema":1,"entries":[]}')
        with self.assertRaises(ValueError):
            m.load(self.project)

    def test_linked_note_refused(self):
        self.write([entry(1)])
        path = self.store / 'active/l-1.json'
        external = self.project.parent / 'external.json'
        external.write_bytes(path.read_bytes())
        path.unlink()
        try:
            path.symlink_to(external)
        except OSError:
            self.skipTest('symlink not available')
        with self.assertRaises(ValueError):
            self.query(['src/mod1/a.py'], ['build.countertest'])

    def test_cli_output_never_exposes_unrelated_or_invalid_data(self):
        self.write([entry(1), entry(2)])
        path = self.store / 'active/l-2.json'
        path.write_text('PRIVATE_DO_NOT_PRINT')
        argv = [sys.executable, '-B', str(SCRIPT), '--project', str(self.project), 'route', '--signal', 'build.countertest']
        ok = subprocess.run(argv + ['--path', 'src/mod1/a.py'], capture_output=True, check=True)
        self.assertNotIn(b'PRIVATE_DO_NOT_PRINT', ok.stdout)
        self.assertLessEqual(len(ok.stdout), m.OUTPUT_MAX)
        failed = subprocess.run(argv + ['--path', 'src/mod2/a.py'], capture_output=True)
        self.assertEqual(failed.returncode, 2)
        self.assertEqual(json.loads(failed.stdout)['status'], 'refused')
        self.assertNotIn(b'PRIVATE_DO_NOT_PRINT', failed.stdout + failed.stderr)


if __name__ == '__main__':
    unittest.main()
