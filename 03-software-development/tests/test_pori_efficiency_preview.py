"""Synthetic, offline regression cases for the five optional efficiency tools."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1] / 'tools'
if not TOOLS.is_dir():
    TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import pori_usage as usage
import pori_gate_plan as gate
import pori_capsule_v2 as capsule
import pori_context as context
import pori_index_v2 as index
import pori_index as base
from pori_local import digest, json_bytes

RUN = '11111111-2222-3333-4444-555555555555'


class Preview(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()

    def write(self, name, data):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data if isinstance(data, bytes) else data.encode('utf-8'))
        return p

    def obj(self, name, value):
        return self.write(name, json_bytes(value))

    def capture(self, name='usage.jsonl', input=100, output=20, cache=30, reason=5):
        return self.write(name, b''.join(json_bytes(e) for e in [
            {'type':'turn.started'}, {'type':'item.completed','item':{'type':'command_execution','id':'item_1','exit_code':0,'command':'private fixture'}},
            {'type':'turn.completed','usage':{'input_tokens':input,'cached_input_tokens':cache,'output_tokens':output,'reasoning_output_tokens':reason}}]))

    def policy(self):
        return self.obj('policy.json', {'schema':1,'reviewed':True,'rules':[{'glob':'docs/*','gate':'FAST'},{'glob':'src/*','gate':'MODULE'},{'glob':'src/shared/*','gate':'INTEGRATION'},{'glob':'package.json','gate':'PACKAGE'}]})

    def snapshot(self, paths, complete=True, uncertain=False, diff='b'*64):
        return self.obj('snapshot.json', {'schema':1,'reviewed':True,'head':'a'*40,'diff_sha256':diff,'environment_sha256':'c'*64,'paths':paths,'complete':complete,'uncertain':uncertain})

    def log(self, data, step_exit=1):
        d = f'.pori-local/evidence/run-{RUN}'
        p = self.write(d+'/step-01.log', data)
        self.obj(d+'/manifest.json',{'schema':1,'run_id':RUN,'project':str(self.root)})
        self.obj(d+'/receipt.json',{'schema':1,'run_id':RUN,'evidence':str(p.parent),'exit_code':step_exit,'steps':[{'step':1,'log':'step-01.log','exit_code':step_exit}]})
        return p

    def prepare_index(self):
        self.write('.gitignore','/.pori-local/\n'); (self.root/'.pori-local').mkdir()
        self.write('src/a.py','import os\nfrom . import core\ndef alpha():\n    pass\nclass Alpha:\n    pass\n')
        self.write('src/b.py','def alpha():\n    pass\ndef alphabet():\n    pass\n')
        self.write('src/c.ts','import x from "./x";\nexport function alpha() {}\n')
        base.refresh(self.root,['src'],True)

    def test_usage_observed(self):
        r = usage.report(self.capture()); self.assertEqual(r['observed_input_plus_output'],120); self.assertEqual(r['uncached_input_tokens'],70)
        self.assertEqual(r['usage']['reasoning_output_tokens'],5); self.assertIsNone(r['usage']['cache_write_input_tokens']); self.assertNotIn('private fixture',json.dumps(r))

    def test_usage_compare(self):
        r=usage.compare(self.capture('a.jsonl'),self.capture('b.jsonl',60,10,20,2),True,True)
        self.assertEqual(r['difference_tokens'],50); self.assertAlmostEqual(r['reduction_percent'],41.667); self.assertTrue(r['comparable_and_acceptance_attested'])

    def test_usage_missing_is_unknown(self):
        r=usage.report(self.write('partial.jsonl','{"type":"turn.started"}\n')); self.assertIsNone(r['observed_input_plus_output']); self.assertEqual(r['status'],'failed_or_incomplete_capture')

    def test_usage_duplicate_terminal(self):
        p=self.capture(); p.write_bytes(p.read_bytes()+b'{"type":"turn.completed","usage":{}}\n'); self.assertRaises(ValueError,usage.report,p)

    def test_usage_invalid_cache(self):
        self.assertRaises(ValueError,usage.report,self.capture(cache=101))

    def test_usage_duplicate_json(self):
        p=self.write('dup.jsonl','{"type":"turn.started","type":"turn.completed"}\n'); self.assertRaises(ValueError,usage.report,p)

    def test_usage_refuse_unreviewed_compare(self):
        p=self.capture(); self.assertRaises(ValueError,usage.compare,p,p,False,False)

    def test_gate_specific_and_max(self):
        p=self.policy(); r=gate.plan(self.root,p,self.snapshot(['src/a.py','src/shared/b.py']),'FAST'); self.assertEqual(r['recommended_minimum'],'INTEGRATION'); self.assertTrue(r['below_recommended_minimum'])

    def test_gate_unmatched_and_partial(self):
        p=self.policy(); self.assertEqual(gate.plan(self.root,p,self.snapshot(['new.file']),None)['recommended_minimum'],'INTEGRATION'); self.assertEqual(gate.plan(self.root,p,self.snapshot(['docs/a.md'],False),None)['recommended_minimum'],'INTEGRATION')

    def test_gate_package_and_milestone(self):
        p=self.policy(); self.assertEqual(gate.plan(self.root,p,self.snapshot(['package.json']),None)['recommended_minimum'],'PACKAGE'); self.assertEqual(gate.plan(self.root,p,self.snapshot(['docs/a.md']),None,True)['recommended_minimum'],'PACKAGE')

    def test_gate_repeat_does_not_skip(self):
        p=self.policy(); s=self.snapshot(['docs/a.md']); a=gate.plan(self.root,p,s,'PACKAGE'); prior=self.obj('prior.json',a); b=gate.plan(self.root,p,s,'PACKAGE',prior_file=prior)
        self.assertTrue(b['same_prior_request_fingerprint']); self.assertFalse(b['automatic_skip']); self.assertFalse(gate.plan(self.root,p,self.snapshot(['docs/a.md'],diff='d'*64),'PACKAGE',prior_file=prior)['same_prior_request_fingerprint'])

    def test_gate_porcelain_rename(self):
        self.assertEqual(gate.porcelain_paths(b'R  src/new.py\x00src/old.py\x00?? src/x.py\x00'),(['src/new.py','src/old.py','src/x.py'],True)); self.assertRaises(ValueError,gate.porcelain_paths,b'R  bad\x00')

    def test_gate_reject_traversal(self):
        self.assertRaises(ValueError,gate.plan,self.root,self.policy(),self.snapshot(['../other']),None)

    def test_capsule_first_last(self):
        raw=b'warning x\n'+b'error: fixture\n'*30+b'error TS1000: final\n'; p=self.log(raw); r=capsule.inspect(self.root,RUN,1,'typescript')
        self.assertEqual(r['first_failure_like'],2); self.assertEqual(r['last_failure_like'],32); self.assertIn(32,r['candidate_lines']); self.assertLessEqual(len(r['candidate_lines']),16); self.assertEqual(r['sha256'],digest(raw)); self.assertEqual(p.read_bytes(),raw); self.assertFalse(r['raw_text_included'])

    def test_capsule_expand_and_changed_hash(self):
        p=self.log(b'first\nerror: fixture\nthird\n'); r=capsule.inspect(self.root,RUN,1); q=capsule.inspect(self.root,RUN,1,selection=(r['sha256'],2,1,True)); self.assertEqual(q['lines'][0]['text'],'error: fixture\n'); p.write_bytes(b'changed\n'); self.assertRaises(ValueError,capsule.inspect,self.root,RUN,1,selection=(r['sha256'],1,1,True))

    def test_capsule_large_stream(self):
        p=self.log((b'x'*1000+b'\n')*35000+b'error: end\n'); r=capsule.inspect(self.root,RUN,1); self.assertGreater(r['raw_bytes'],32*1024*1024); self.assertEqual(r['last_failure_like'],35001)

    def test_capsule_wrong_receipt(self):
        p=self.log(b'hello\n'); self.obj(str((p.parent/'receipt.json').relative_to(self.root)),{'schema':1,'run_id':RUN,'evidence':'wrong'}); self.assertRaises(ValueError,capsule.inspect,self.root,RUN,1)

    def test_capsule_requires_review(self):
        self.log(b'error\n'); r=capsule.inspect(self.root,RUN,1); self.assertRaises(ValueError,capsule.inspect,self.root,RUN,1,selection=(r['sha256'],1,1,False))

    def test_context_metadata_repeat_and_head(self):
        phrase='Do not repeat unrelated diagnostic execution.'
        self.write('AGENTS.md',phrase+'\n'+('x'*4500)); self.write('CURRENT_STATE.md','HEAD: '+'a'*40+'\n- '+phrase); self.write('.agents/skills/x/SKILL.md','---\nname: x\ndescription: test routing\n---\nbody\n')
        r=context.measure(self.root,['AGENTS.md','CURRENT_STATE.md','.agents/skills/x/SKILL.md'],True,'a'*40)
        self.assertEqual(r['exact_normalized_repeated_line_groups'],1); self.assertTrue(next(x for x in r['files'] if x['path']=='AGENTS.md')['over_budget']); self.assertEqual(next(x for x in r['files'] if x['path']=='CURRENT_STATE.md')['head_hint'],'match'); self.assertGreater(r['known_simple_skill_metadata_approx_bytes'],0); self.assertIsNone(r['token_count']); self.assertNotIn(phrase,json.dumps(r))

    def test_context_multiline_metadata_unknown(self):
        self.write('SKILL.md','---\nname: x\ndescription: |\n  multi\n---\n'); self.assertEqual(context.measure(self.root,['SKILL.md'],True)['unknown_skill_metadata_count'],1)

    def test_context_refuse_unreviewed_and_unknown(self):
        self.write('AGENTS.md','safe'); self.assertRaises(ValueError,context.measure,self.root,['AGENTS.md'],False); self.assertRaises(ValueError,context.measure,self.root,['credentials.json'],True)

    def test_index_filters_and_page(self):
        self.prepare_index(); a=index.query(self.root,'alpha','src','function','exact',1,None,True); self.assertEqual(len(a['results']),1); self.assertTrue(a['next_cursor']); b=index.query(self.root,'alpha','src','function','exact',1,a['next_cursor'],True); self.assertNotEqual(a['results'][0]['path'],b['results'][0]['path']); self.assertEqual(a['snapshot_matches'],3)

    def test_index_stale_and_changed_cursor(self):
        self.prepare_index(); a=index.query(self.root,'alpha','src','function','exact',1,None,True); self.write('src/b.py','def changed(): pass\n'); b=index.query(self.root,'alpha','src','function','exact',12,None,True); self.assertGreater(b['stale_or_invalid'],0); base.refresh(self.root,['src'],True); self.assertRaises(ValueError,index.query,self.root,'alpha','src','function','exact',1,a['next_cursor'],True)

    def test_index_imports(self):
        self.prepare_index(); r=index.imports(self.root,'src/a.py',True); self.assertEqual({x['module'] for x in r['results']},{'os','.'}); self.assertEqual(index.imports(self.root,'src/c.ts',True)['results'][0]['module'],'./x')

    def test_index_scope_prefix_boundary(self):
        self.prepare_index(); r=index.query(self.root,'alpha','src/a.py',None,'exact',12,None,True); self.assertEqual({x['path'] for x in r['results']},{'src/a.py'}); self.assertFalse(r['complete'])

    def test_cli_no_raw_error(self):
        p=self.write('bad.jsonl',b'{"private fixture":'); r=subprocess.run([sys.executable,'-B',str(TOOLS/'pori_usage.py'),'report',str(p)],env=os.environ,capture_output=True,check=False); self.assertEqual(r.returncode,2); self.assertNotIn(b'private fixture',r.stdout+r.stderr); self.assertLessEqual(len(r.stdout),4096); self.assertEqual(json.loads(r.stdout)['status'],'refused')

    def test_cli_offline_guard(self):
        command='from pori_local import offline_guard; import sys; offline_guard(); sys.audit("socket.connect",None,None)'
        r=subprocess.run([sys.executable,'-B','-c',command],env={**os.environ,'PYTHONPATH':os.pathsep.join([str(TOOLS),os.environ.get('PYTHONPATH','')])},capture_output=True,check=False); self.assertNotEqual(r.returncode,0); self.assertIn(b'PermissionError',r.stderr)

    def test_index_cli_invalid_syntax_no_raw(self):
        self.write('src/bad.py','private_fixture = (\n'); r=subprocess.run([sys.executable,'-B',str(TOOLS/'pori_index_v2.py'),'--project',str(self.root),'imports','--path','src/bad.py','--reviewed-content'],env=os.environ,capture_output=True,check=False); self.assertEqual(r.returncode,2); self.assertNotIn(b'private_fixture',r.stdout+r.stderr)


if __name__ == '__main__':
    unittest.main()
