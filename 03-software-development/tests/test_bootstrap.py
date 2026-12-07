import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / 'tools' if (BASE / 'tools' / 'pori_run.py').is_file() else BASE))
try:
    import bootstrap
except ImportError:
    bootstrap = None


@unittest.skipIf(bootstrap is None, 'bootstrap is intentionally not installed into adopting projects')
class BootstrapTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.source, self.project = root/'source', root/'project'
        self.source.mkdir()
        self.project.mkdir()
        for path, content in [('templates/AGENTS.md','new rules'), ('templates/CURRENT_STATE.md','state'),
                              ('templates/.gitignore.example','ignore'), ('.agents/skills/sample/SKILL.md','skill'),
                              ('tools/pori_run.py','runner'), ('tools/bootstrap.py','installer'),
                              ('examples/codex/hooks.json.example','{}')]:
            target = self.source/path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content)

    def test_preview_and_copy_missing_only(self):
        (self.project/'AGENTS.md').write_text('existing')
        with contextlib.redirect_stdout(io.StringIO()):
            bootstrap.install(self.source, self.project)
        self.assertEqual(list(self.project.iterdir()), [self.project/'AGENTS.md'])
        with contextlib.redirect_stdout(io.StringIO()):
            bootstrap.install(self.source, self.project, True)
            bootstrap.install(self.source, self.project, True)
        self.assertEqual((self.project/'AGENTS.md').read_text(), 'existing')
        self.assertEqual((self.project/'CURRENT_STATE.md').read_text(), 'state')
        self.assertTrue((self.project/'.agents/skills/sample/SKILL.md').is_file())
        self.assertTrue((self.project/'.pori-standard/.gitignore.example').is_file())
        self.assertFalse((self.project/'.codex/hooks.json').exists())
        self.assertFalse((self.project/'tools/pori-standard/bootstrap.py').exists())

    def test_overlap_refused(self):
        with self.assertRaises(ValueError):
            bootstrap.plan(self.source, self.source)


if __name__ == '__main__':
    unittest.main()
