"""Explicit single Codex exec capture; no hidden invocation or extra model."""
from pathlib import Path
import subprocess
import sys
import time
import uuid
sys.dont_write_bytecode=True
from pori_local import checked, digest, read_bytes, require, json_bytes, emit, cli_error, offline_guard
from pori_efficiency_common import Parser, MIB
from pori_evidence import meta, obj, record, observation, capture_hash


def capture(project, store, executable, executable_sha, prompt_file, metadata, approved=False, timeout=3600):
    require(approved,'Explicit Codex invocation approval required'); m=meta(metadata)
    project=checked(project,True); store=checked(store,True); exe=checked(executable,False)
    require(store!=project and store not in project.parents and project not in store.parents,'Use a separate private local store')
    require(exe.suffix.lower() not in ('.bat','.cmd','.ps1') and capture_hash(exe,256*MIB)==executable_sha,'Executable identity mismatch')
    require(type(timeout) is int and 1<=timeout<=86400,'Invalid timeout')
    prompt=read_bytes(prompt_file,64*1024); require(prompt and digest(prompt)==m['task_sha256'],'Prompt identity mismatch'); prompt.decode('utf-8')
    agents=read_bytes(project/'AGENTS.md',64*1024); require(digest(agents)==m['agents_sha256'],'AGENTS identity mismatch')
    folder=store/('pori-capture-'+uuid.uuid4().hex); folder.mkdir(mode=0o700)
    with (folder/'metadata.json').open('xb') as f: f.write(json_bytes(m))
    started=time.monotonic(); code=None; state='interrupted_or_failed_to_start'
    # No trust, approval-bypass, external provider, arbitrary flags, retry or shell.
    argv=[str(exe),'exec','--json','--sandbox',m['sandbox'],'--model',m['model'],'-c','model_reasoning_effort='+m['effort'],'-']
    try:
        with (folder/'stdout.jsonl').open('xb') as out, (folder/'stderr.log').open('xb') as err:
            result=subprocess.run(argv,cwd=project,input=prompt,stdout=out,stderr=err,shell=False,timeout=timeout,check=False)
            code=result.returncode; state='exited'
    except subprocess.TimeoutExpired: state='timeout_child_only'
    except KeyboardInterrupt: state='interrupted_child_only'
    except OSError: state='failed_to_start_or_write'
    wall=int((time.monotonic()-started)*1000)
    try: output_sha=capture_hash(folder/'stdout.jsonl',256*MIB)
    except (OSError,ValueError): output_sha=None
    receipt={'schema':1,'state':state,'exit_code':code,'wall_ms':wall,'metadata_sha256':digest(json_bytes(m)),'stdout_sha256':output_sha}
    with (folder/'execution.json').open('xb') as f: f.write(json_bytes(receipt))
    return {'status':state,'run_id':folder.name,'exit_code':code,'wall_ms':wall,'acceptance':'unknown','raw_output_included':False}


def finalize(folder, observations):
    folder=checked(folder,True); m=meta(obj(folder/'metadata.json')); e=obj(folder/'execution.json')
    require(set(e)=={'schema','state','exit_code','wall_ms','metadata_sha256','stdout_sha256'} and e['schema']==1 and e['metadata_sha256']==digest(json_bytes(m)), 'Invalid capture receipt')
    o=observation(observations)
    require((type(e['exit_code']) is int) == (e['state']=='exited'), 'Inconsistent process receipt')
    require(e['state'] in ('exited','timeout_child_only','interrupted_child_only','failed_to_start_or_write','interrupted_or_failed_to_start'), 'Invalid process state')
    if e['state']!='exited' or e['exit_code']!=0: require(o['acceptance']!='pass','Incomplete process cannot pass')
    code=e['exit_code'] if type(e['exit_code']) is int else -1
    path=folder/'stdout.jsonl'
    if e['stdout_sha256'] is None:
        require(o['acceptance']!='pass','Unverified capture cannot pass')
        return record(None,m,o,e['wall_ms'],code if code!=0 else -1,'explicit_wrapper')
    r=record(path,m,o,e['wall_ms'],code,'explicit_wrapper')
    if r['capture_sha256'] is None:
        require(capture_hash(path,256*MIB)==e['stdout_sha256'],'Capture changed')
    else:
        require(r['capture_sha256']==e['stdout_sha256'],'Capture changed')
    require(o['acceptance']!='pass' or r['capture_complete'],'Incomplete capture cannot pass')
    return r


def main():
    p=Parser(description=__doc__); sub=p.add_subparsers(dest='mode',required=True); r=sub.add_parser('run')
    for key in ('project','store','executable','prompt-file','metadata'): r.add_argument('--'+key,type=Path,required=True)
    r.add_argument('--executable-sha256',required=True); r.add_argument('--approved-codex-run',action='store_true'); r.add_argument('--timeout',type=int,default=3600)
    f=sub.add_parser('finalize'); f.add_argument('--folder',type=Path,required=True); f.add_argument('--observations',type=Path,required=True)
    a=p.parse_args()
    if a.mode=='finalize':
        offline_guard(); return finalize(a.folder,obj(a.observations))
    return capture(a.project,a.store,a.executable,a.executable_sha256,a.prompt_file,obj(a.metadata),a.approved_codex_run,a.timeout)


if __name__=='__main__':
    try:
        result=main(); emit(result)
        raise SystemExit(0 if result.get('status') in (None,'exited') and result.get('exit_code',0)==0 else 1)
    except (OSError,ValueError,TypeError,KeyError,RecursionError,OverflowError) as exc:
        raise SystemExit(cli_error(exc))
