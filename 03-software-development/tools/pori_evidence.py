"""Opt-in local evidence, bounded reads, checkpoint and paired pilot analysis."""
import hashlib
import math
import os
from pathlib import Path
import re
import statistics
import sys
sys.dont_write_bytecode = True
import pori_usage
import pori_context
import pori_capsule_v2
from pori_local import checked, digest, json_bytes, read_bytes, relpath, require, strict_json, OUTPUT_LIMIT, emit, cli_error, offline_guard
from pori_efficiency_common import HEAD, SHA, Parser, stream_file, MIB

ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}\Z')
GATES = ('FAST', 'MODULE', 'INTEGRATION', 'PACKAGE', 'FINAL')
COUNTS = ('files_touched', 'human_interventions', 'builds', 'retries', 'compactions', 'refusals')
METRICS = ('input_tokens', 'cached_input_tokens', 'cache_write_input_tokens', 'output_tokens', 'reasoning_output_tokens', 'uncached_input_tokens', 'total_tokens', 'cache_fraction', 'completed_command_items', 'wall_ms', *COUNTS)
META = ('schema', 'reviewed', 'task_id', 'repeat', 'arm', 'order', 'kind', 'variant', 'model', 'effort', 'cache_condition', 'head', 'task_sha256', 'environment_sha256', 'initial_state_sha256', 'acceptance_sha256', 'agents_sha256', 'cli_version', 'sandbox')


def obj(path, limit=256*1024):
    value = strict_json(read_bytes(path, limit))
    require(isinstance(value, dict), 'Expected JSON object')
    return value


def integer(v, limit=10**15):
    return type(v) is int and 0 <= v <= limit


def identifier(v):
    return isinstance(v, str) and ID.fullmatch(v) is not None


def hash_ok(v):
    return isinstance(v, str) and SHA.fullmatch(v) is not None


def meta(value):
    require(isinstance(value, dict) and set(value) == set(META) and value['schema'] == 1 and value['reviewed'] is True, 'Reviewed metadata required')
    require(all(identifier(value[k]) for k in ('task_id', 'variant', 'model', 'effort', 'cli_version')), 'Invalid identifier')
    require(integer(value['repeat'], 1000) and value['repeat'] > 0 and value['arm'] in ('baseline', 'pori') and value['order'] in ('AB', 'BA'), 'Invalid pair identity')
    require(value['kind'] in ('small', 'module', 'milestone') and value['cache_condition'] in ('cold', 'warm', 'unknown') and value['sandbox'] in ('read-only', 'workspace-write'), 'Invalid pilot stratum')
    require(isinstance(value['head'], str) and HEAD.fullmatch(value['head']) and all(hash_ok(value[k]) for k in ('task_sha256', 'environment_sha256', 'initial_state_sha256', 'acceptance_sha256', 'agents_sha256')), 'Invalid fingerprint')
    return dict(value)


def observation(value):
    require(isinstance(value, dict) and set(value) == {'reviewed', 'acceptance', 'gate', *COUNTS} and value['reviewed'] is True, 'Reviewed observations required')
    require(value['acceptance'] in ('pass', 'fail', 'unknown') and value['gate'] in (*GATES, 'unknown'), 'Invalid acceptance or gate')
    require(all(value[k] is None or integer(value[k]) for k in COUNTS), 'Invalid count')
    return dict(value)


def capture_hash(path, limit=256*MIB):
    h=hashlib.sha256(); total=0
    with stream_file(path,limit) as (f,size):
        for block in iter(lambda:f.read(MIB),b''):
            h.update(block); total+=len(block)
        require(total==size,'Incomplete hash read')
    return h.hexdigest()


def record(capture, metadata, observations, wall_ms, exit_code, source='external_capture'):
    m, o = meta(metadata), observation(observations)
    require(integer(wall_ms) and type(exit_code) is int and -2**31 <= exit_code <= 2**31-1, 'Invalid execution observation')
    require(source in ('external_capture', 'explicit_wrapper'), 'Invalid capture source')
    sha=None
    try:
        u=pori_usage.report(capture, include_hash=True); sha=u['capture_sha256']
    except (OSError, ValueError, TypeError, KeyError, RecursionError, OverflowError):
        u=None
    metrics = dict.fromkeys(METRICS)
    if u:
        metrics.update(u['usage'])
        metrics['uncached_input_tokens'] = u['uncached_input_tokens']
        metrics['total_tokens'] = u['observed_input_plus_output']
        metrics['completed_command_items'] = u['completed_item_counts']['command_execution']
        inp, cache = metrics['input_tokens'], metrics['cached_input_tokens']
        metrics['cache_fraction'] = cache/inp if inp and cache is not None else None
    metrics.update({k:o[k] for k in COUNTS}); metrics['wall_ms'] = wall_ms
    return {'schema':1, 'metadata':m, 'observations':o, 'metrics':metrics, 'exit_code':exit_code,
            'capture_complete': bool(u and u['status']=='completed_capture'), 'capture_sha256':sha, 'source':source, 'billing_or_quota':None}


def validate_record(r):
    require(isinstance(r, dict) and set(r)=={'schema','metadata','observations','metrics','exit_code','capture_complete','capture_sha256','source','billing_or_quota'} and r['schema']==1, 'Invalid record')
    meta(r['metadata']); o=observation(r['observations']); v=r['metrics']
    require(isinstance(v, dict) and set(v)==set(METRICS) and type(r['capture_complete']) is bool and type(r['exit_code']) is int and r['source'] in ('external_capture','explicit_wrapper') and r['billing_or_quota'] is None, 'Invalid record fields')
    require((r['capture_sha256'] is None or hash_ok(r['capture_sha256'])) and (not r['capture_complete'] or hash_ok(r['capture_sha256'])), 'Invalid capture identity')
    require(all(v[k] is None or integer(v[k], 2*10**15) for k in METRICS if k!='cache_fraction') and integer(v['wall_ms']), 'Invalid metrics')
    require(all(v[k]==o[k] for k in COUNTS), 'Conflicting observations')
    i,c,w,t,z=(v[k] for k in ('input_tokens','cached_input_tokens','cache_write_input_tokens','output_tokens','reasoning_output_tokens'))
    require(i is None or c is None or c<=i, 'Invalid cache'); require(i is None or w is None or w<=i, 'Invalid cache write'); require(t is None or z is None or z<=t, 'Invalid reasoning')
    require(v['total_tokens']==(i+t if i is not None and t is not None else None) and v['uncached_input_tokens']==(i-c if i is not None and c is not None else None), 'Invalid totals')
    expected=c/i if i and c is not None else None
    require(v['cache_fraction']==expected and not isinstance(v['cache_fraction'],bool), 'Invalid fraction')
    return r


def paired(records, setup=None, maintenance=None, costs_reviewed=False):
    require(1<=len(records)<=1000, 'Record budget exceeded')
    require((setup is None and maintenance is None) or (costs_reviewed and integer(setup) and integer(maintenance)), 'Reviewed measured costs required')
    pairs={}; quality={a:{'pass':0,'fail':0,'unknown':0,'incomplete':0} for a in ('baseline','pori')}
    seen=set()
    for r in records:
        validate_record(r); sha=r['capture_sha256']
        if sha is not None:
            require(sha not in seen,'Duplicate capture hash'); seen.add(sha)
        m=r['metadata']; a=m['arm']; q=quality[a]; q[r['observations']['acceptance']]+=1
        q['incomplete']+=int(not r['capture_complete'] or r['exit_code']!=0)
        slot=pairs.setdefault((m['task_id'],m['repeat']),{}); require(a not in slot,'Duplicate pair arm'); slot[a]=r
    rejected={'missing_arm':0,'mismatch':0,'unaccepted_or_incomplete':0,'unknown_total':0,'unknown_cache':0,'task_conflict':0}
    tasks={}; strata=set(); orders=set(); kinds=set(); cache_conditions=set(); signatures={}; conflicts=set()
    same=[k for k in META if k not in ('arm','agents_sha256')]
    for (task,_), pair in pairs.items():
        if set(pair)!={'baseline','pori'}: rejected['missing_arm']+=1; continue
        a,b=pair['baseline'],pair['pori']; x,y=a['metadata'],b['metadata']
        if a['source']!=b['source'] or any(x[k]!=y[k] for k in same): rejected['mismatch']+=1; continue
        if any(not r['capture_complete'] or r['exit_code']!=0 or r['observations']['acceptance']!='pass' or r['observations']['gate']=='unknown' for r in (a,b)): rejected['unaccepted_or_incomplete']+=1; continue
        if a['metrics']['total_tokens'] is None or b['metrics']['total_tokens'] is None: rejected['unknown_total']+=1; continue
        if x['cache_condition']=='unknown': rejected['unknown_cache']+=1; continue
        sig=tuple(x[k] for k in META if k not in ('arm','repeat','order'))+(y['agents_sha256'],a['source'])
        if task in signatures and signatures[task]!=sig: conflicts.add(task)
        signatures[task]=sig; tasks.setdefault(task,[]).append((a,b))
    for task in conflicts:
        rejected['task_conflict']+=len(tasks.pop(task))
    for runs in tasks.values():
        for a,b in runs:
            x=a['metadata']; strata.add((x['variant'],x['model'],x['effort'],x['cli_version'],x['sandbox'],x['environment_sha256'],x['cache_condition'],a['source']))
            orders.add(x['order']); kinds.add(x['kind']); cache_conditions.add(x['cache_condition'])
    stats={}
    for k in METRICS:
        per_task=[]; before=[]; after=[]
        for runs in tasks.values():
            ds=[a['metrics'][k]-b['metrics'][k] for a,b in runs if a['metrics'][k] is not None and b['metrics'][k] is not None]
            if ds:
                per_task.append(statistics.median(ds))
                both=[(a['metrics'][k],b['metrics'][k]) for a,b in runs if a['metrics'][k] is not None and b['metrics'][k] is not None]
                before.append(statistics.median(x for x,y in both)); after.append(statistics.median(y for x,y in both))
        if per_task:
            stats[k]={'n':len(per_task),'median_saved':round(statistics.median(per_task),6),'min':round(min(per_task),6),'max':round(max(per_task),6)}
            if k in ('total_tokens','cache_fraction','uncached_input_tokens','wall_ms'):
                stats[k].update({'median_before':round(statistics.median(before),6),'median_after':round(statistics.median(after),6)})
    eligible= len(tasks)>=20 and all(len(v)>=2 and {a['metadata']['order'] for a,b in v}=={'AB','BA'} for v in tasks.values()) and len(strata)==1 and orders=={'AB','BA'} and len(kinds)==3 and not any(rejected.values())
    # Median of per-task paired savings, with setup and only maintenance NOT already measured in the Pori arm.
    saving=stats.get('total_tokens',{}).get('median_saved'); net=saving-maintenance if saving is not None and maintenance is not None else None
    n=math.ceil(setup/net) if eligible and net is not None and net>0 else None
    ratios=[statistics.median((a['metrics']['total_tokens']-b['metrics']['total_tokens'])/a['metrics']['total_tokens']*100 for a,b in runs if a['metrics']['total_tokens']>0) for runs in tasks.values() if all(a['metrics']['total_tokens']>0 for a,b in runs)]
    return {'status':'paired_pilot_observed' if eligible else 'case_study_only','records':len(records),'pairs':len(pairs),'eligible_pairs':sum(map(len,tasks.values())), 'distinct_tasks':len(tasks), 'min_repeats':min(map(len,tasks.values()),default=0),'rejected':rejected,'quality':quality,'strata_count':len(strata),'orders':sorted(orders),'kinds':sorted(kinds),'cache_conditions':sorted(cache_conditions),'task_median_paired_differences':stats,'median_paired_total_reduction_percent':round(statistics.median(ratios),3) if eligible and len(ratios)==len(tasks) else None,'break_even':{'setup_tokens':setup,'extra_maintenance_tokens_per_task':maintenance,'median_net_saved':net,'n_tasks':n,'eligible_pilot_required':True},'billing_or_quota':None}


def project_key(project):
    return digest(os.path.normcase(str(checked(project,True))).encode('utf-8'))


def policy(project, path, sha):
    require(hash_ok(sha), 'Pinned approved policy hash required'); raw=read_bytes(path,64*1024)
    require(digest(raw)==sha,'Policy changed'); p=strict_json(raw)
    require(isinstance(p,dict) and set(p)=={'schema','reviewed','project_sha256','files'} and p['schema']==1 and p['reviewed'] is True and p['project_sha256']==project_key(project),'Wrong or unreviewed policy')
    require(isinstance(p['files'],dict) and 1<=len(p['files'])<=64,'Policy file limit')
    for name,value in p['files'].items():
        relpath(name); require(isinstance(value,dict) and set(value)=={'sha256','mode'} and hash_ok(value['sha256']) and value['mode'] in ('source','capsule'), 'Invalid policy entry')
        require(not any(x.casefold() in ('.git','.env','credentials','secrets','auth.json','.ssh') or x.casefold().startswith('.env.') or x.casefold().endswith(('.pem','.key','.pfx')) for x in Path(name).parts),'Sensitive path refused')
    return p['files']


def authorize(project, policy_file, policy_sha, name, mode):
    project=checked(project,True); name=relpath(name).as_posix(); p=policy(project,policy_file,policy_sha)
    require(name in p and p[name]['mode']==mode,'Outside approved scope')
    return project/name,p[name]['sha256']


def read_source(project, policy_file, policy_sha, name, start, count, known=None, reuse=False):
    p, expected=authorize(project,policy_file,policy_sha,name,'source'); raw=read_bytes(p,256*1024)
    require(digest(raw)==expected,'Approved content changed')
    require(type(start) is int and start>=1 and type(count) is int and 1<=count<=40,'Invalid range')
    ls=raw.decode('utf-8').splitlines(keepends=True); require(start<=len(ls) and '\x00' not in ''.join(ls),'Invalid source range')
    if reuse and known==expected:
        return {'status':'same_bytes_reuse_only_if_retained','sha256':expected,'text_included':False,'start':start,'count':count,'acceptance':None}
    out={'status':'reviewed_untrusted_source','sha256':expected,'lines':[],'next_line':None}
    for n,line in enumerate(ls[start-1:start-1+count],start):
        require(len(line.encode('utf-8'))<=1024,'Long line'); out['lines'].append({'line':n,'text':line})
        if len(json_bytes(out))>OUTPUT_LIMIT-128: out['lines'].pop(); break
    require(out['lines'],'Narrow range'); nxt=start+len(out['lines']); out['next_line']=nxt if nxt<=len(ls) else None
    return out


def read_log(project, policy_file, policy_sha, run_id, step, start, count):
    p,_,_=pori_capsule_v2.log_path(project,run_id,step)
    _,sha=authorize(project,policy_file,policy_sha,p.relative_to(checked(project,True)).as_posix(),'capsule')
    return pori_capsule_v2.inspect(project,run_id,step,selection=(sha,start,count,True))


def context_gate(project, files):
    result=pori_context.measure(project,files,True); rows=result['files']; agents=[r for r in rows if Path(r['path']).name in ('AGENTS.md','AGENTS.override.md')]
    require(agents,'Select at least one AGENTS file')
    return {'status':'context_budget_pass' if all(r['bytes']<=1024 for r in agents) else 'context_budget_fail','agents':[{ 'path':r['path'],'bytes':r['bytes'],'limit':1024} for r in agents], 'selected_bytes':result['total_selected_bytes'],'skill_metadata_approx_bytes':result['known_simple_skill_metadata_approx_bytes'],'unknown_skill_metadata_count':result['unknown_skill_metadata_count'],'repeated_line_groups':result['exact_normalized_repeated_line_groups'],'actual_context_tokens':None}


def checkpoint(path, head, diff, environment):
    require(isinstance(head,str) and HEAD.fullmatch(head) and hash_ok(diff) and hash_ok(environment),'Invalid current fingerprints')
    raw=read_bytes(path,4096); s=strict_json(raw); require(isinstance(s,dict) and set(s)=={'schema','head','diff_sha256','environment_sha256','done','next','evidence'} and s['schema']==1,'Invalid checkpoint')
    require(isinstance(s['head'],str) and HEAD.fullmatch(s['head']) and hash_ok(s['diff_sha256']) and hash_ok(s['environment_sha256']),'Invalid checkpoint fingerprints')
    require(all(isinstance(s[k],str) and 0<len(s[k].encode('utf-8'))<=1024 for k in ('done','next','evidence')),'Invalid checkpoint fields')
    match=(s['head'],s['diff_sha256'],s['environment_sha256'])==(head,diff,environment)
    return {'status':'matching_operator_snapshot' if match else 'stale_checkpoint','snapshot_sha256':digest(raw),'git_independently_verified':False,'test_reuse_authorized':False,'next':'Review relevant NEXT and evidence locally; revalidate affected checks.'}


def main():
    p=Parser(description=__doc__); sub=p.add_subparsers(dest='mode',required=True)
    r=sub.add_parser('record'); r.add_argument('--capture',type=Path,required=True); r.add_argument('--metadata',type=Path,required=True); r.add_argument('--observations',type=Path,required=True); r.add_argument('--wall-ms',type=int,required=True); r.add_argument('--exit-code',type=int,required=True)
    b=sub.add_parser('benchmark'); b.add_argument('records',type=Path,nargs='*'); b.add_argument('--manifest',type=Path); b.add_argument('--setup-tokens',type=int); b.add_argument('--extra-maintenance-tokens',type=int); b.add_argument('--costs-reviewed',action='store_true')
    c=sub.add_parser('context-gate'); c.add_argument('--project',type=Path,default=Path.cwd()); c.add_argument('--file',action='append',required=True)
    s=sub.add_parser('checkpoint'); s.add_argument('file',type=Path); s.add_argument('--head',required=True); s.add_argument('--diff-sha256',required=True); s.add_argument('--environment-sha256',required=True)
    for mode in ('read','log'):
        t=sub.add_parser(mode); t.add_argument('--project',type=Path,default=Path.cwd()); t.add_argument('--policy',type=Path,required=True); t.add_argument('--policy-sha256',required=True); t.add_argument('--start',type=int,required=True); t.add_argument('--count',type=int,default=10)
        if mode=='read': t.add_argument('--path',required=True); t.add_argument('--known-sha256'); t.add_argument('--reuse-confirmed',action='store_true')
        else: t.add_argument('--run-id',required=True); t.add_argument('--step',type=int,default=1)
    a=p.parse_args()
    if a.mode=='record': return record(a.capture,obj(a.metadata),obj(a.observations),a.wall_ms,a.exit_code)
    if a.mode=='benchmark':
        require(bool(a.records)!=bool(a.manifest),'Select records or an explicit manifest')
        paths=a.records
        if a.manifest:
            manifest=checked(a.manifest,False); names=strict_json(read_bytes(manifest,256*1024))
            require(isinstance(names,list) and 1<=len(names)<=1000,'Invalid record manifest')
            paths=[manifest.parent/relpath(x) for x in names]
        require(1<=len(paths)<=1000,'Record budget exceeded'); return paired([obj(x,16*1024) for x in paths],a.setup_tokens,a.extra_maintenance_tokens,a.costs_reviewed)
    if a.mode=='context-gate': return context_gate(a.project,a.file)
    if a.mode=='checkpoint': return checkpoint(a.file,a.head,a.diff_sha256,a.environment_sha256)
    if a.mode=='read': return read_source(a.project,a.policy,a.policy_sha256,a.path,a.start,a.count,a.known_sha256,a.reuse_confirmed)
    return read_log(a.project,a.policy,a.policy_sha256,a.run_id,a.step,a.start,a.count)


if __name__=='__main__':
    offline_guard()
    try:
        result=main(); emit(result)
        raise SystemExit(1 if result.get('status')=='context_budget_fail' else 0)
    except (OSError, ValueError, TypeError, KeyError, SyntaxError, RecursionError, OverflowError) as exc:
        raise SystemExit(cli_error(exc))
