"""Synthetic, offline verification of the optional local tools; no real user data."""
import ast
import hashlib
import json
from pathlib import Path
import os
import socket
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import uuid

BASE = Path(__file__).resolve().parents[1]
TOOLS = BASE / 'tools' if (BASE / 'tools' / 'pori_local.py').is_file() else BASE
sys.dont_write_bytecode = True
sys.path.insert(0, str(TOOLS))
import pori_local as common
import pori_capsule as cap
import pori_index as index
import pori_doctor as doctor


class LocalToolsTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix='pori-synthetic-')
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name).resolve() / 'project'
        self.project.mkdir()
        (self.project / '.pori-local').mkdir()
        (self.project / '.gitignore').write_text('.pori-local/\n', encoding='utf-8')
        self.src = self.project / 'src'
        self.src.mkdir()
        self.py = self.src / 'sample.py'
        self.py.write_text('import math\n\nclass Example:\n    @staticmethod\n    def calculate():\n        return 2\n', encoding='utf-8')
        self.ts = self.src / 'sample.ts'
        self.ts.write_text('export interface Item {}\nexport function calculateOther() {}\n', encoding='utf-8')
        self.run_id = str(uuid.uuid4())
        self.evidence = self.project / '.pori-local' / 'evidence' / ('run-' + self.run_id)
        self.evidence.mkdir(parents=True)
        self.log = self.evidence / 'step-01.log'
        self.raw = b'build progress\nWARNING: fixture\nFAILED: synthetic assertion\nsecret=synthetic-local-canary\n'
        self.log.write_bytes(self.raw)
        (self.evidence / 'manifest.json').write_text(json.dumps({'schema': 1, 'run_id': self.run_id, 'project': str(self.project)}), encoding='utf-8')
        (self.evidence / 'receipt.json').write_text(json.dumps({'schema': 1, 'run_id': self.run_id, 'evidence': str(self.evidence), 'exit_code': 7, 'steps': [{'step': 1, 'exit_code': 7, 'log': 'step-01.log'}]}), encoding='utf-8')

    def cli(self, module, *args, exit_code=0):
        p = subprocess.run([sys.executable, '-B', str(TOOLS / module), '--project', str(self.project), *args],
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=15, check=False)
        self.assertEqual(p.returncode, exit_code, (module, p.stderr, p.stdout))
        self.assertLessEqual(len(p.stdout), common.OUTPUT_LIMIT)
        return json.loads(p.stdout)

    def snapshot(self):
        return {p.relative_to(self.project).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in self.project.rglob('*') if p.is_file() and not p.is_symlink()}

    def test_capsule_preserves_exit_raw_hash_and_hides_text(self):
        before = self.snapshot()
        r = self.cli('pori_capsule.py', '--run-id', self.run_id, 'inspect')
        self.assertEqual((r['run_exit_code'], r['step_exit_code']), (7, 7))
        self.assertEqual(r['sha256'], hashlib.sha256(self.raw).hexdigest())
        self.assertEqual(r['candidate_lines'], [2, 3])
        self.assertEqual(r['keyword_candidate_count'], 2)
        self.assertTrue(r['review_required'])
        self.assertNotIn('synthetic-local-canary', json.dumps(r))
        self.assertEqual(before, self.snapshot())

    def test_capsule_explicit_bounded_exact_range(self):
        args = ('--run-id', self.run_id, 'expand', '--sha256', common.digest(self.raw), '--start', '2', '--count', '2')
        self.cli('pori_capsule.py', *args, exit_code=2)
        r = self.cli('pori_capsule.py', *args, '--reviewed-content')
        self.assertEqual(r['lines'], [{'line': 2, 'text': 'WARNING: fixture\n'}, {'line': 3, 'text': 'FAILED: synthetic assertion\n'}])
        self.assertTrue(r['complete_range'])
        self.assertEqual(self.log.read_bytes(), self.raw)

    def test_capsule_refuses_changed_and_untrusted_paths(self):
        self.log.write_bytes(self.raw + b'new\n')
        with self.assertRaises(ValueError):
            cap.expand(self.project, self.run_id, 1, common.digest(self.raw), 1, 1, True)
        with self.assertRaises(ValueError):
            cap.capsule(self.project, '../other', 1)
        receipt = self.evidence / 'receipt.json'
        obj = json.loads(receipt.read_text())
        obj['steps'][0]['log'] = '../../private.txt'
        receipt.write_text(json.dumps(obj))
        with self.assertRaises(ValueError):
            cap.capsule(self.project, self.run_id, 1)

    def test_capsule_long_binary_and_overflow_not_fake_evidence(self):
        self.log.write_bytes(b'error ' + b'x' * 2000 + b'\n')
        r = cap.capsule(self.project, self.run_id, 1)
        with self.assertRaises(ValueError):
            cap.expand(self.project, self.run_id, 1, r['sha256'], 1, 1, True)
        self.log.write_bytes(b'error\xff\n')
        r = cap.capsule(self.project, self.run_id, 1)
        with self.assertRaises(UnicodeError):
            cap.expand(self.project, self.run_id, 1, r['sha256'], 1, 1, True)
        with mock.patch.object(cap, 'LOG_LIMIT', 3):
            with self.assertRaises(ValueError):
                cap.capsule(self.project, self.run_id, 1)

    def test_index_opt_in_only_and_explicit_scope(self):
        before = self.snapshot()
        self.cli('pori_index.py', 'refresh', '--scope', 'src', exit_code=2)
        self.cli('pori_index.py', 'refresh', '--scope', '.', '--approved-local-store', exit_code=2)
        self.cli('pori_index.py', 'query', '--name', 'calculate', exit_code=2)
        self.assertEqual(before, self.snapshot())
        r = self.cli('pori_index.py', 'refresh', '--scope', 'src', '--approved-local-store')
        self.assertEqual(r['parsed'], 2)
        self.assertEqual(set(self.snapshot()) - set(before), {'.pori-local/code-index.json'})

    def test_incremental_parse_reuse_and_local_changes(self):
        self.assertEqual(index.refresh(self.project, ['src'], True)['parsed'], 2)
        before = self.snapshot()
        r = index.refresh(self.project, ['src'], True)
        self.assertEqual((r['parsed'], r['reused']), (0, 2))
        self.assertFalse(r['cache_written'])
        self.assertEqual(before, self.snapshot())
        self.py.write_text('def newSymbol():\n    return 3\n', encoding='utf-8')
        with mock.patch.object(index, 'extract', wraps=index.extract) as parser:
            r = index.refresh(self.project, ['src'], True)
            self.assertEqual(parser.call_count, 1)
            self.assertEqual((r['parsed'], r['reused']), (1, 1))
        self.assertEqual(index.query(self.project, 'newSymbol', 8)['results'][0]['start'], 1)
        self.assertEqual(index.query(self.project, 'calculate', 8)['results'][0]['parser'], 'lexical_anchors')

    def test_index_stale_hash_and_read_only_queries(self):
        index.refresh(self.project, ['src'], True)
        before = self.snapshot()
        r = self.cli('pori_index.py', 'query', '--name', 'calculate')
        self.assertEqual(r['results'][0]['path'], 'src/sample.py')
        self.assertEqual(r['results'][0]['start'], 4)
        self.assertEqual(r['results'][0]['end'], 6)
        self.assertFalse(r['complete'])
        self.assertEqual(before, self.snapshot())
        self.py.write_text('def calculate():\n    return 999\n', encoding='utf-8')
        r = index.query(self.project, 'calculate', 8)
        self.assertEqual(r['stale_or_invalid_candidates_checked'], 1)
        self.assertFalse(any(x['path'] == 'src/sample.py' for x in r['results']))

    def test_index_unfold_opt_in_and_hash(self):
        index.refresh(self.project, ['src'], True)
        r = index.query(self.project, 'calculate', 1)['results'][0]
        with self.assertRaises(ValueError):
            index.unfold(self.project, r['path'], r['sha256'], 4, 3, False)
        lines = index.unfold(self.project, r['path'], r['sha256'], 4, 3, True)
        self.assertIn('def calculate()', lines['lines'][1]['text'])
        self.py.write_text('changed')
        with self.assertRaises(ValueError):
            index.unfold(self.project, r['path'], r['sha256'], 4, 3, True)

    def test_index_exclusion_and_no_source_bodies_in_cache(self):
        for p in ['node_modules/lib.py', 'vendor/lib.py', '.hidden.py', 'secrets/data.py', 'credentials.py', 'dist/built.ts']:
            path = self.src / p
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('def SyntheticPrivateCanary():\n    pass\n', encoding='utf-8')
        self.py.write_text('def keep():\n    return "LOCAL_CANARY_BODY"\n', encoding='utf-8')
        r = index.refresh(self.project, ['src'], True)
        self.assertEqual(r['indexed_files'], 2)
        cache = (self.project / '.pori-local/code-index.json').read_text()
        self.assertNotIn('LOCAL_CANARY_BODY', cache)
        self.assertNotIn('SyntheticPrivateCanary', cache)
        self.assertEqual(index.query(self.project, 'SyntheticPrivateCanary', 8)['returned'], 0)

    def test_index_path_validation_and_ignore_approval(self):
        for name in ('../outside', '/src', 'C:/src', 'src/../src', 'src\\sample.py', '.pori-local'):
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    index.refresh(self.project, [name], True)
        (self.project / '.gitignore').write_text('other/\n')
        with self.assertRaises(ValueError):
            index.refresh(self.project, ['src'], True)

    def test_index_foreign_or_invalid_cache_not_overwritten(self):
        target = self.project / '.pori-local/code-index.json'
        target.write_text('{"unrelated":"keep"}', encoding='utf-8')
        before = target.read_bytes()
        with self.assertRaises(ValueError):
            index.refresh(self.project, ['src'], True)
        self.assertEqual(target.read_bytes(), before)
        target.unlink()
        index.refresh(self.project, ['src'], True)
        data = json.loads(target.read_text())
        data['project'] = 'foreign'
        target.write_text(json.dumps(data))
        before = target.read_bytes()
        with self.assertRaises(ValueError):
            index.refresh(self.project, ['src'], True)
        self.assertEqual(target.read_bytes(), before)

    def test_index_invalid_cached_symbol_refused_on_query(self):
        index.refresh(self.project, ['src'], True)
        target = self.project / '.pori-local/code-index.json'
        data = json.loads(target.read_text())
        data['files']['src/sample.py']['symbols'][0]['name'] = 'InjectedSymbol'
        target.write_text(json.dumps(data))
        r = index.query(self.project, 'InjectedSymbol', 8)
        self.assertEqual(r['returned'], 0)
        self.assertEqual(r['stale_or_invalid_candidates_checked'], 1)

    def test_index_bounded_query_and_parse_failure(self):
        self.py.write_text('\n'.join(f'def fn_{i}(): pass' for i in range(160)), encoding='utf-8')
        (self.src / 'invalid.py').write_text('def !bad')
        r = index.refresh(self.project, ['src'], True)
        self.assertEqual(r['truncated_files'], 1)
        self.assertEqual(r['parser_failures'], 1)
        r = self.cli('pori_index.py', 'query', '--name', 'fn_', '--limit', '12')
        self.assertLessEqual(r['returned'], 12)
        self.assertGreater(r['omitted_or_unverified'], 0)

    def test_doctor_is_read_only_and_does_not_read_config_contents(self):
        c = self.project / '.codex/config.toml'
        c.parent.mkdir()
        c.write_text('SECRET_CONFIG_CANARY=do-not-output')
        before = self.snapshot()
        r = self.cli('pori_doctor.py')
        self.assertEqual(r['codex_config'], 'present')
        self.assertEqual(r['hook_trust'], 'unknown')
        self.assertEqual(r['codex_version'], None)
        self.assertFalse(r['fix_applied'])
        self.assertFalse(r['git_ignore_and_tracking_verified'])
        self.assertNotIn('SECRET_CONFIG_CANARY', json.dumps(r))
        self.assertEqual(before, self.snapshot())

    def test_doctor_missing_store_not_created(self):
        # Use a second empty directory; even a missing installation is read-only.
        empty = self.project / 'empty'
        empty.mkdir()
        r = doctor.inspect(empty)
        self.assertEqual(r['local_store'], 'missing')
        self.assertEqual(list(empty.iterdir()), [])

    def test_runtime_offline_guard_blocks_socket_and_process(self):
        # Attempts are made only in a synthetic subprocess, with no endpoint.
        code = ('import sys,socket,subprocess; sys.path.insert(0,sys.argv[1]); '
                'import pori_local; pori_local.offline_guard(); '
                'tests=[lambda:socket.socket(),lambda:subprocess.Popen([sys.executable,"-c","pass"])]; '
                'exec("for f in tests:\\n try: f()\\n except PermissionError: continue\\n raise SystemExit(7)")')
        r = subprocess.run([sys.executable, '-B', '-c', code, str(TOOLS)], capture_output=True, timeout=15)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_runtime_static_import_and_process_surface(self):
        allowed = {'argparse', 'ast', 'hashlib', 'io', 'json', 'os', 'pathlib', 're', 'shutil', 'stat', 'sys', 'tempfile', 'pori_local'}
        forbidden = {'eval', 'exec', 'compile', '__import__', 'system', 'popen', 'Popen', 'spawn', 'execv', 'startfile', 'socket', 'connect', 'urlopen', 'getaddrinfo', 'dlopen'}
        for name in ('pori_local.py', 'pori_capsule.py', 'pori_index.py', 'pori_doctor.py'):
            tree = ast.parse((TOOLS / name).read_text(encoding='utf-8'))
            for n in ast.walk(tree):
                if isinstance(n, ast.Import):
                    for a in n.names:
                        self.assertIn(a.name.split('.')[0], allowed)
                if isinstance(n, ast.ImportFrom):
                    self.assertIn((n.module or '').split('.')[0], allowed)
                if isinstance(n, ast.Call):
                    f = n.func
                    # re.compile compiles a regular expression, not executable Python.
                    if (isinstance(f, ast.Attribute) and f.attr == 'compile' and
                            isinstance(f.value, ast.Name) and f.value.id == 're'):
                        continue
                    self.assertNotIn(f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else '', forbidden)

    def test_duplicate_json_and_output_budget_fail_closed(self):
        with self.assertRaises(ValueError):
            common.strict_json(b'{"a":1,"a":2}')
        with self.assertRaises(ValueError):
            common.emit({'oversize': 'x' * 5000})

    def test_links_and_hardlinks_refused(self):
        link = self.src / 'alias.py'
        # Windows symlinks may require privileges; report this independently.
        try:
            link.symlink_to(self.py)
        except (OSError, NotImplementedError):
            self.skipTest('Filesystem does not permit symbolic link fixture')
        with self.assertRaises(ValueError):
            common.read_bytes(link, index.MAX_FILE)
        r = index.refresh(self.project, ['src'], True)
        self.assertEqual(r['indexed_files'], 2)
        self.assertNotIn('alias.py', (self.project / '.pori-local/code-index.json').read_text())

    def test_hardlink_refused(self):
        link = self.src / 'hard.py'
        try:
            os.link(self.py, link)
        except (OSError, NotImplementedError):
            self.skipTest('Filesystem does not permit hardlink fixture')
        with self.assertRaises(ValueError):
            common.read_bytes(link, index.MAX_FILE)


if __name__ == '__main__':
    unittest.main()
