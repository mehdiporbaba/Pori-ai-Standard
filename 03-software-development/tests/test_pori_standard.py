import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / 'tools' if (BASE / 'tools' / 'pori_run.py').is_file() else BASE))
import pori_run as m
import pori_gate as g


class RunTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.project = self.root / 'project'
        self.project.mkdir()
        self.scratch = self.root / 'scratch'

    def run_code(self, code, **kwargs):
        return m.run([[sys.executable, '-B', '-c', code]], project=self.project, scratch_root=self.scratch, **kwargs)

    def test_success_cleanup_preserves_log_and_artifact(self):
        original = os.environ.get('TEMP')
        r = self.run_code("import os,pathlib; p=pathlib.Path(os.environ['TEMP']); assert p==pathlib.Path(os.environ['PORI_SCRATCH']); (p/'result.zip').write_bytes(b'abc'); print('fixture')", joined=True, preserve=['result.zip'])
        self.assertEqual(r['exit_code'], 0)
        self.assertEqual(r['cleanup'], 'removed')
        self.assertFalse(Path(r['scratch']).exists())
        self.assertEqual((Path(r['evidence'])/'artifacts'/'result.zip').read_bytes(), b'abc')
        self.assertIn('fixture', (Path(r['evidence'])/'step-01.log').read_text())
        self.assertEqual(json.loads((Path(r['evidence'])/'receipt.json').read_text())['cleanup'], 'removed')
        self.assertEqual(os.environ.get('TEMP'), original)
        self.assertGreaterEqual(r['logical_bytes_removed'], 3)

    def test_failure_retains_scratch_and_exit_code(self):
        r = self.run_code("import sys; print('failed'); sys.exit(7)", joined=True)
        self.assertEqual(r['exit_code'], 7)
        self.assertEqual(r['cleanup'], 'retained_failure')
        self.assertTrue(Path(r['scratch']).is_dir())
        self.assertIn('failed', (Path(r['evidence'])/'step-01.log').read_text())

    def test_unjoined_and_keep(self):
        r = self.run_code('pass')
        self.assertEqual(r['cleanup'], 'retained_unverified')
        self.assertNotEqual(r['exit_code'], 0)
        kept = self.run_code('pass', joined=True, keep=True)
        self.assertEqual(kept['cleanup'], 'retained_explicit')
        self.assertEqual(kept['exit_code'], 0)
        self.assertTrue(Path(kept['scratch']).exists())

    def test_unrelated_and_inventory_read_only(self):
        r = self.run_code('pass', joined=True, keep=True)
        unrelated = self.scratch / 'unrelated'
        unrelated.mkdir()
        (unrelated / 'keep').write_text('keep')
        r2 = self.run_code('pass', joined=True)
        self.assertEqual(r2['cleanup'], 'removed')
        before = m.inventory(self.project, self.scratch)
        self.assertEqual(len(before), 2)
        self.assertTrue(Path(r['scratch']).exists())
        self.assertEqual((unrelated/'keep').read_text(), 'keep')

    def test_missing_artifact_keeps_workspace(self):
        r = self.run_code('pass', joined=True, preserve=['missing.zip'])
        self.assertNotEqual(r['exit_code'], 0)
        self.assertTrue(Path(r['scratch']).exists())

    def test_unmarked_nonempty_and_overlap_refused(self):
        self.scratch.mkdir()
        (self.scratch/'keep').write_text('keep')
        with self.assertRaises(ValueError):
            self.run_code('pass', joined=True)
        self.assertEqual((self.scratch/'keep').read_text(), 'keep')
        with self.assertRaises(ValueError):
            m.roots(self.project, self.project)
        with self.assertRaises(ValueError):
            m.roots(self.project, self.project/'other')

    def test_marker_change_refused(self):
        r = self.run_code("import os,pathlib; (pathlib.Path(os.environ['TEMP'])/'.pori-run.json').write_text('{}')", joined=True)
        self.assertNotEqual(r['exit_code'], 0)
        self.assertTrue(Path(r['scratch']).exists())

    def test_link_refused(self):
        target = self.root/'outside'
        target.mkdir()
        (target/'keep').write_text('keep')
        probe = self.root/'probe'
        try:
            probe.symlink_to(target, target_is_directory=True)
        except OSError:
            self.skipTest('symlink privilege unavailable')
        probe.unlink()
        code = "import os,pathlib; (pathlib.Path(os.environ['TEMP'])/'link').symlink_to(" + repr(str(target)) + ",target_is_directory=True)"
        r = self.run_code(code, joined=True)
        self.assertNotEqual(r['exit_code'], 0)
        self.assertTrue(Path(r['scratch']).exists())
        self.assertEqual((target/'keep').read_text(), 'keep')

    def test_cancel_retains(self):
        with patch.object(m.subprocess, 'Popen', side_effect=KeyboardInterrupt):
            r = self.run_code('pass', joined=True)
        self.assertEqual(r['exit_code'], 130)
        self.assertTrue(Path(r['scratch']).exists())

    def test_cleanup_error_reported(self):
        with patch.object(m.shutil, 'rmtree', side_effect=PermissionError('locked fixture')):
            r = self.run_code('pass', joined=True)
        self.assertNotEqual(r['exit_code'], 0)
        self.assertEqual(r['cleanup'], 'retained_or_partial')
        self.assertTrue(Path(r['scratch']).exists())

    def test_gate_stops_on_first_failure(self):
        result = m.run([[sys.executable, '-B', '-c', 'raise SystemExit(4)'], [sys.executable, '-B', '-c', 'print("not run")']], project=self.project, scratch_root=self.scratch, joined=True)
        self.assertEqual(result['exit_code'], 4)
        self.assertEqual(len(result['steps']), 1)


class GateTests(unittest.TestCase):
    def test_unreviewed_and_incomplete_configs_rejected(self):
        with self.assertRaises(ValueError):
            g.load_gate({'schema':1, 'reviewed':False, 'gates':{}}, 'FAST')
        with self.assertRaises(ValueError):
            g.load_gate({'schema':1, 'reviewed':True, 'gates':{}}, 'FAST')

    def test_reviewed_gate_loads_only_selected_commands(self):
        conf = {'schema':1, 'reviewed':True, 'gates': {name:{'commands':[[sys.executable,'-V']], 'joined':True} for name in g.GATES}}
        self.assertEqual(g.load_gate(conf, 'FAST'), ([[sys.executable, '-V']], True, []))

    def test_hook_outputs_json_no_continuation(self):
        script = Path(m.__file__).with_name('stop_hook.py')
        for event in ('Stop', 'Interrupt', 'Other'):
            r = subprocess.run([sys.executable, '-B', str(script)], input=json.dumps({'hook_event_name':event,'transcript_path':'DO_NOT_READ'}), text=True, capture_output=True, check=True)
            out = json.loads(r.stdout)
            self.assertNotIn('decision', out)
            self.assertNotIn('DO_NOT_READ', r.stdout)


if __name__ == '__main__':
    unittest.main()
