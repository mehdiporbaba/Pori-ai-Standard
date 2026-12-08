"""Synthetic regressions; no real Codex account, network or user logs."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace

TOOLS=Path(__file__).resolve().parents[1]/'tools'
if not TOOLS.is_dir(): TOOLS=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(TOOLS))
import pori_capture as cap
import pori_evidence as ev
from pori_local import digest,json_bytes
from pori_efficiency_common import stream_file

H='a'*64

class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name).resolve(); self.project=self.root/'project'; self.project.mkdir()
        self.store=self.root/'store'; self.store.mkdir(); self.prompt=self.write('prompt.txt',b'fix synthetic bug')
        self.agents=self.write('project/AGENTS.md',b'fixed instructions')
        self.exe=self.write('codex.exe',b'fake executable, never executed')
        self.seq=0

    def write(self,name,data):
        p=self.root/name; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(data); return p

    def data(self,arm='baseline',task='t1',repeat=1,kind='small',order='AB'):
        return {'schema':1,'reviewed':True,'task_id':task,'repeat':repeat,'arm':arm,'order':order,'kind':kind,'variant':'full','model':'fixture-model','effort':'medium','cache_condition':'warm','head':'a'*40,'task_sha256':digest(self.prompt.read_bytes()),'environment_sha256':H,'initial_state_sha256':H,'acceptance_sha256':H,'agents_sha256':digest(self.agents.read_bytes()),'cli_version':'fixture-1','sandbox':'read-only'}

    def obs(self,acceptance='pass'):
        return {'reviewed':True,'acceptance':acceptance,'gate':'MODULE',**{k:1 for k in ev.COUNTS}}

    def capture(self,i=100,o=20,c=30):
        self.seq+=1
        events=[{'type':'thread.started','thread_id':str(self.seq)},{'type':'turn.started'}, {'type':'turn.completed','usage':{'input_tokens':i,'cached_input_tokens':c,'output_tokens':o,'reasoning_output_tokens':2}}]
        return self.write('capture'+str(self.seq)+'.jsonl',b''.join(json_bytes(e) for e in events))

    def rec(self,arm='baseline',task='t1',repeat=1,kind='small',order='AB',acceptance='pass'):
        return ev.record(self.capture(100 if arm=='baseline' else 70),self.data(arm,task,repeat,kind,order),self.obs(acceptance),100,0)

    def test_record_usage_not_double_counted(self):
        r=self.rec(); self.assertEqual(r['metrics']['total_tokens'],120); self.assertEqual(r['metrics']['uncached_input_tokens'],70); self.assertEqual(r['metrics']['cache_fraction'],.3); self.assertIsNone(r['metrics']['cache_write_input_tokens']); self.assertIsNone(r['billing_or_quota']); ev.validate_record(r)

    def test_incomplete_capture_is_unknown(self):
        r=ev.record(self.write('partial',b'{"type":"turn.started"}\n'),self.data(),self.obs('fail'),100,1); self.assertFalse(r['capture_complete']); self.assertIsNone(r['metrics']['total_tokens']); ev.validate_record(r)

    def test_corrupt_capture_and_missing(self):
        for p in (self.write('bad',b'not json'),self.root/'missing'):
            r=ev.record(p,self.data(),self.obs('unknown'),0,1); self.assertFalse(r['capture_complete']); self.assertIsNone(r['capture_sha256'])

    def test_tampered_totals_refused(self):
        r=self.rec(); r['metrics']['total_tokens']=1; self.assertRaises(ValueError,ev.validate_record,r)

    def test_duplicate_capture_refused(self):
        r=self.rec(); q=copy.deepcopy(r); q['metadata']['arm']='pori'; self.assertRaises(ValueError,ev.paired,[r,q])

    def test_case_study_not_benchmark(self):
        r=ev.paired([self.rec(),self.rec('pori')],100,5,True); self.assertEqual(r['status'],'case_study_only'); self.assertIsNone(r['median_paired_total_reduction_percent']); self.assertIsNone(r['break_even']['n_tasks'])

    def test_failed_arm_visible(self):
        r=ev.paired([self.rec(),self.rec('pori',acceptance='fail')]); self.assertEqual(r['eligible_pairs'],0); self.assertEqual(r['quality']['pori']['fail'],1); self.assertEqual(r['rejected']['unaccepted_or_incomplete'],1)

    def test_mismatch_and_unpaired(self):
        a,b=self.rec(),self.rec('pori'); b['metadata']['effort']='high'; r=ev.paired([a,b,self.rec(task='t2')]); self.assertEqual(r['rejected']['mismatch'],1); self.assertEqual(r['rejected']['missing_arm'],1)

    def test_repeat_identity_conflict(self):
        rs=[self.rec(),self.rec('pori'),self.rec(repeat=2,order='BA'),self.rec('pori',repeat=2,order='BA')]; rs[2]['metadata']['head']=rs[3]['metadata']['head']='b'*40; r=ev.paired(rs); self.assertEqual(r['rejected']['task_conflict'],2); self.assertEqual(r['distinct_tasks'],0)

    def test_paired_synthetic_threshold_and_break_even(self):
        rs=[self.rec(a,'task'+str(t),r,('small','module','milestone')[t%3],('AB','BA')[r-1]) for t in range(20) for r in (1,2) for a in ('baseline','pori')]
        s=ev.paired(rs,100,5,True); self.assertEqual(s['status'],'paired_pilot_observed'); self.assertEqual(s['eligible_pairs'],40); self.assertEqual(s['break_even']['n_tasks'],4); self.assertEqual(s['median_paired_total_reduction_percent'],25); self.assertLessEqual(len(json_bytes(s)),4096)
        self.assertIsNone(ev.paired(rs,100,30,True)['break_even']['n_tasks']); self.assertRaises(ValueError,ev.paired,rs,100,5,False)

    def test_unknown_cache_excluded(self):
        a,b=self.rec(),self.rec('pori'); a['metadata']['cache_condition']=b['metadata']['cache_condition']='unknown'; self.assertEqual(ev.paired([a,b])['rejected']['unknown_cache'],1)

    def policy(self,path='src.py',mode='source',data=b'line one\nline two\n'):
        p=self.write('project/'+path,data); policy={'schema':1,'reviewed':True,'project_sha256':ev.project_key(self.project),'files':{path:{'sha256':digest(data),'mode':mode}}}; f=self.write('policy.json',json_bytes(policy)); return p,f,digest(f.read_bytes())

    def test_policy_bounded_read_and_exact_reuse(self):
        p,f,h=self.policy(); r=ev.read_source(self.project,f,h,'src.py',2,1); self.assertEqual(r['lines'][0]['text'],'line two\n'); self.assertIsNone(r['next_line']); r=ev.read_source(self.project,f,h,'src.py',2,1,digest(p.read_bytes()),True); self.assertFalse(r['text_included'])

    def test_policy_changes_rejected(self):
        p,f,h=self.policy(); p.write_bytes(b'changed'); self.assertRaises(ValueError,ev.read_source,self.project,f,h,'src.py',1,1); f.write_bytes(b'{}'); self.assertRaises(ValueError,ev.policy,self.project,f,h)

    def test_policy_wrong_scope_mode_or_path(self):
        p,f,h=self.policy(); self.assertRaises(ValueError,ev.authorize,self.project,f,h,'../x','source'); self.assertRaises(ValueError,ev.authorize,self.project,f,h,'other.py','source'); self.assertRaises(ValueError,ev.authorize,self.project,f,h,'src.py','capsule')

    def test_policy_sensitive_path(self):
        p,f,h=self.policy('.env'); self.assertRaises(ValueError,ev.policy,self.project,f,h)

    def test_policy_rejects_symlink_and_hardlink(self):
        p,f,h=self.policy(); original=self.write('outside',p.read_bytes()); p.unlink()
        try: p.symlink_to(original)
        except (OSError,NotImplementedError): self.skipTest('symlink not available')
        self.assertRaises((OSError,ValueError),ev.read_source,self.project,f,h,'src.py',1,1); p.unlink()
        try: p.hardlink_to(original)
        except (OSError,NotImplementedError): self.skipTest('hardlink not available')
        self.assertRaises(ValueError,ev.read_source,self.project,f,h,'src.py',1,1)

    def test_race_detected_on_open_stream(self):
        p=self.write('race',b'old'); self.assertRaises(ValueError,self.changed_stream,p)

    def changed_stream(self,p):
        with stream_file(p,1024) as (f,size):
            f.read(); p.write_bytes(b'longer')

    def test_checkpoint_matches_but_no_test_reuse(self):
        p=self.write('checkpoint.json',json_bytes({'schema':1,'head':'a'*40,'diff_sha256':H,'environment_sha256':H,'done':'done','next':'next','evidence':'fixture'})); r=ev.checkpoint(p,'a'*40,H,H); self.assertEqual(r['status'],'matching_operator_snapshot'); self.assertFalse(r['test_reuse_authorized']); self.assertEqual(ev.checkpoint(p,'b'*40,H,H)['status'],'stale_checkpoint')

    def test_context_gate_boundary(self):
        self.agents.write_bytes(b'a'*1024); self.assertEqual(ev.context_gate(self.project,['AGENTS.md'])['status'],'context_budget_pass'); self.agents.write_bytes(b'a'*1025); self.assertEqual(ev.context_gate(self.project,['AGENTS.md'])['status'],'context_budget_fail')

    def invoke(self):
        return cap.capture(self.project,self.store,self.exe,digest(self.exe.read_bytes()),self.prompt,self.data(),True,30)

    def test_wrapper_explicit_single_call(self):
        data=self.capture().read_bytes()
        def fake(argv,**kwargs):
            self.assertEqual(argv[1:4],['exec','--json','--sandbox']); self.assertFalse(kwargs['shell']); self.assertEqual(kwargs['input'],self.prompt.read_bytes()); kwargs['stdout'].write(data); return subprocess.CompletedProcess(argv,0)
        with patch.object(cap.subprocess,'run',side_effect=fake) as run:
            r=self.invoke(); self.assertEqual(run.call_count,1)
        folder=self.store/r['run_id']; rec=cap.finalize(folder,self.obs()); self.assertTrue(rec['capture_complete']); self.assertEqual(rec['source'],'explicit_wrapper'); (folder/'stdout.jsonl').write_bytes(b'changed'); self.assertRaises(ValueError,cap.finalize,folder,self.obs())

    def test_wrapper_no_approval_no_call(self):
        with patch.object(cap.subprocess,'run') as run:
            self.assertRaises(ValueError,cap.capture,self.project,self.store,self.exe,digest(self.exe.read_bytes()),self.prompt,self.data()); run.assert_not_called()

    def test_wrapper_timeout_retains_evidence(self):
        with patch.object(cap.subprocess,'run',side_effect=subprocess.TimeoutExpired('fixture',30)) as run:
            r=self.invoke(); self.assertEqual(run.call_count,1)
        self.assertEqual(r['status'],'timeout_child_only'); folder=self.store/r['run_id']; self.assertTrue((folder/'execution.json').is_file()); self.assertRaises(ValueError,cap.finalize,folder,self.obs()); self.assertFalse(cap.finalize(folder,self.obs('unknown'))['capture_complete'])

    def test_wrapper_interruption_not_pass(self):
        with patch.object(cap.subprocess,'run',side_effect=KeyboardInterrupt): r=self.invoke()
        self.assertEqual(r['status'],'interrupted_child_only'); self.assertRaises(ValueError,cap.finalize,self.store/r['run_id'],self.obs())

    def test_wrapper_rejects_bad_binary_or_store(self):
        with patch.object(cap.subprocess,'run') as run:
            self.assertRaises(ValueError,cap.capture,self.project,self.store,self.exe,H,self.prompt,self.data(),True); self.assertRaises(ValueError,cap.capture,self.project,self.project,self.exe,digest(self.exe.read_bytes()),self.prompt,self.data(),True); run.assert_not_called()


    def test_usage_hash_includes_every_byte(self):
        p=self.capture(); raw=b'\xef\xbb\xbf'+p.read_bytes()+b'\n'; p.write_bytes(raw)
        r=ev.record(p,self.data(),self.obs(),20,0); self.assertEqual(r['capture_sha256'],digest(raw))

    def test_source_mismatch_refused_as_pair(self):
        a,b=self.rec(),self.rec('pori'); b['source']='explicit_wrapper'; self.assertEqual(ev.paired([a,b])['rejected']['mismatch'],1)

    def test_mock_reparse_refused(self):
        p,f,h=self.policy(); orig=Path.lstat
        def fake(path):
            v=orig(path)
            if path==p: return SimpleNamespace(st_mode=v.st_mode,st_file_attributes=0x400)
            return v
        with patch.object(Path,'lstat',fake): self.assertRaises(ValueError,ev.read_source,self.project,f,h,'src.py',1,1)

    def test_capsule_policy_scope_and_log_identity(self):
        run='11111111-2222-3333-4444-555555555555'; folder='.pori-local/evidence/run-'+run
        p,f,h=self.policy(folder+'/step-01.log','capsule',b'error: fixture\nline two\n')
        self.write('project/'+folder+'/manifest.json',json_bytes({'schema':1,'run_id':run,'project':str(self.project)}))
        self.write('project/'+folder+'/receipt.json',json_bytes({'schema':1,'run_id':run,'evidence':str(p.parent),'exit_code':1,'steps':[{'step':1,'log':'step-01.log','exit_code':1}]}))
        self.assertEqual(ev.read_log(self.project,f,h,run,1,1,1)['lines'][0]['text'],'error: fixture\n'); p.write_bytes(b'changed')
        self.assertRaises(ValueError,ev.read_log,self.project,f,h,run,1,1,1)

    def test_wrapper_nonzero_or_incomplete_cannot_pass(self):
        def fake(argv,**kwargs):
            kwargs['stdout'].write(b'{"type":"turn.started"}\n'); return subprocess.CompletedProcess(argv,0)
        with patch.object(cap.subprocess,'run',side_effect=fake): r=self.invoke()
        folder=self.store/r['run_id']; self.assertRaises(ValueError,cap.finalize,folder,self.obs()); self.assertFalse(cap.finalize(folder,self.obs('unknown'))['capture_complete'])


if __name__=='__main__': unittest.main()
