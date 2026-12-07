import contextlib
import copy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / 'tools' if (BASE / 'tools' / 'ci_triage.py').is_file() else BASE))
import ci_triage as c


def receipt(category='infrastructure_deterministic'):
    return {'schema': 1, 'workflow': 'fixture', 'ref': 'refs/heads/development/example', 'event': 'push',
            'head_sha': 'a' * 40, 'current_head_sha': 'a' * 40, 'run_id': 123, 'job_id': 456,
            'run_attempt': 1, 'status': 'completed', 'conclusion': 'failure', 'retry_safe': False,
            'first_failure': {'step': 'preflight', 'category': category, 'evidence': 'synthetic sanitized failure',
                              'transient_verified': False}}


class TriageTest(unittest.TestCase):
    def test_deterministic_and_unknown_are_not_retryable(self):
        for category in c.CATEGORIES:
            with self.subTest(category=category):
                result = c.assess(receipt(category))
                self.assertEqual(result['action'], 'investigate_or_fix_before_new_run')
                self.assertFalse(result['automatic_action'])
                self.assertFalse(result['acceptance_established'])

    def test_one_targeted_transient_retry_only(self):
        data = receipt('infrastructure_transient')
        data['retry_safe'] = True
        data['first_failure']['transient_verified'] = True
        self.assertEqual(c.assess(data)['action'], 'one_targeted_retry_after_review')
        for patch in [{'run_attempt': 2}, {'job_id': None}, {'retry_safe': False}]:
            with self.subTest(patch=patch):
                self.assertEqual(c.assess(dict(data, **patch))['action'], 'investigate_or_fix_before_new_run')

    def test_historical_success_and_failure_do_not_certify_current_head(self):
        data = receipt()
        data['current_head_sha'] = 'b' * 40
        self.assertEqual(c.assess(data)['action'], 'historical_only')
        data.update(conclusion='success', first_failure=None)
        self.assertEqual(c.assess(data)['action'], 'historical_only')

    def test_success_still_needs_coverage_review(self):
        result = c.assess(dict(receipt(), conclusion='success', first_failure=None))
        self.assertEqual(result['action'], 'verify_required_job_and_test_coverage')
        self.assertFalse(result['acceptance_established'])

    def test_nonpass_outcomes_and_active_runs(self):
        for conclusion in ('cancelled', 'skipped', 'neutral', 'action_required', 'stale'):
            result = c.assess(dict(receipt(), conclusion=conclusion, first_failure=None))
            self.assertEqual(result['action'], 'not_a_pass_review_blocker')
        for status in c.ACTIVE:
            result = c.assess(dict(receipt(), status=status, conclusion=None, first_failure=None))
            self.assertEqual(result['action'], 'observe_without_repeated_polling')

    def test_missing_or_inconsistent_evidence_is_refused(self):
        for patch in [{'head_sha': 'short'}, {'run_attempt': True}, {'first_failure': None},
                      {'status': 'queued'}, {'retry_safe': 'true'}, {'schema': True}, {'conclusion': []}]:
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                c.assess(dict(receipt(), **patch))
        data = receipt('security')
        data['first_failure']['transient_verified'] = True
        with self.assertRaises(ValueError):
            c.assess(data)

    def test_timed_out_and_startup_failure_not_automatically_retried(self):
        for conclusion in ('timed_out', 'startup_failure'):
            self.assertEqual(c.assess(dict(receipt(), conclusion=conclusion))['action'], 'investigate_or_fix_before_new_run')

    def test_cli_no_raw_evidence_or_unbounded_input(self):
        with tempfile.TemporaryDirectory() as working:
            path = Path(working) / 'receipt.json'
            data = receipt()
            data['first_failure']['evidence'] = 'PRIVATE_FIXTURE_DO_NOT_ECHO'
            path.write_text(json.dumps(data), encoding='utf-8')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(c.main([str(path)]), 0)
            self.assertNotIn('PRIVATE_FIXTURE_DO_NOT_ECHO', out.getvalue())
            self.assertFalse(json.loads(out.getvalue())['acceptance_established'])
            path.write_bytes(b'x' * 65537)
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(c.main([str(path)]), 2)


if __name__ == '__main__':
    unittest.main()
