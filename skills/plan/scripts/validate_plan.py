#!/usr/bin/env python3
"""Validate a plan; never execute its commands, resolve its URLs or mutate it."""
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys

VOLATILE = {'status', 'blockers', 'attempts', 'completion_evidence_ids', 'evidence', 'mode', 'execution_revision'}

def input_digest(plan):
    # Only runtime statuses are ignored. Source/decision statuses remain authoritative inputs.
    def clean(value, path=()):
        if isinstance(value, dict):
            return {k: clean(v, path+(k,)) for k, v in value.items()
                    if not (k in VOLATILE and not (k == 'status' and ('source' in path or 'decisions' in path)))}
        if isinstance(value, list): return [clean(v, path) for v in value]
        return value
    return hashlib.sha256(json.dumps(clean(plan), sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest()

def validate(plan, planning=False):
    try:
        from jsonschema import Draft202012Validator, FormatChecker
    except ImportError:
        return ['Dependency missing: jsonschema >=4,<5 is required. Install only if your environment permits it.']
    schema = json.loads((Path(__file__).resolve().parent.parent/'references/plan.schema.v1.json').read_text())
    Draft202012Validator.check_schema(schema)
    errors = [f"{'.'.join(map(str,e.absolute_path)) or '$'}: {e.message}" for e in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(plan)]
    if errors: return sorted(errors)
    def need(condition, msg):
        if not condition: errors.append(msg)
    versions=plan['versions']; phases=[p for v in versions for p in v['phases']]; tasks=[t for p in phases for t in p['tasks']]
    checks={x['id']:x for x in plan['checks']}; reqs={x['id']:x for x in plan['requirements']}; evidence={x['id']:x for x in plan['evidence']}
    levels=versions+phases+tasks
    all_objects=levels+list(checks.values())+plan['requirements']+plan['decisions']+plan['constraints']+plan['evidence']+[p['investigation_gate'] for p in phases]
    all_ids=[x['id'] for x in all_objects]
    need(len(all_ids)==len(set(all_ids)), 'All object IDs must be globally unique')
    # Detect duplicates even before dictionary construction loses them.
    for key in ('checks','requirements','evidence'):
        need(len(plan[key])==len({x['id'] for x in plan[key]}),f'{key}: duplicate IDs')
    task_map={x['id']:x for x in tasks}; phase_map={x['id']:x for x in phases}
    phase_pos={p['id']:i for i,p in enumerate(phases)}
    task_phase={t['id']:p['id'] for p in phases for t in p['tasks']}
    digest=input_digest(plan)
    def current(e):
        need(e['subject_revision']==plan['execution_revision'], f"{e['id']}: stale execution revision")
        need(e['input_digest']==digest, f"{e['id']}: stale planning input digest")
    for e in evidence.values():
        need((e['check_id'] is None)!=(e['task_id'] is None), f"{e['id']}: evidence must identify exactly one check or task")
        if e['check_id'] is not None: need(e['check_id'] in checks,f"{e['id']}: unknown check")
        if e['task_id'] is not None: need(e['task_id'] in task_map,f"{e['id']}: unknown task")
    for group in (versions,phases,tasks):
        nodes={x['id']:x for x in group}
        visiting=set(); visited=set()
        def visit(k):
            if k in visiting: errors.append(f'{k}: dependency cycle'); return
            if k in visited: return
            visiting.add(k)
            for dep in nodes[k]['depends_on']:
                if dep in nodes: visit(dep)
            visiting.remove(k); visited.add(k)
        for node in group:
            for dep in node['depends_on']:
                need(dep in nodes,f"{node['id']}: unknown or cross-level dependency {dep}")
                if dep in nodes and node['status'] in ('in_progress','completed'):
                    need(nodes[dep]['status']=='completed',f"{node['id']}: dependency {dep} incomplete")
            visit(node['id'])
    for node in levels:
        for c in node['check_ids']: need(c in checks,f"{node['id']}: unknown check {c}")
        need(node['status']!='blocked' or bool(node['blockers']),f"{node['id']}: blocked status needs blockers")
        need(node['status']!='completed' or not node['blockers'],f"{node['id']}: completed with blockers")
        x=node['execution']
        need(not x['repository_paths'] or x['path_basis'] is not None,f"{node['id']}: repository paths require observed basis")
        need(x['authorization']!='granted' or x['authorization_reference'] is not None,f"{node['id']}: granted authorization needs source")
        if node['status']=='completed':
            need(all(c in checks and checks[c]['status'] in ('passed','not_applicable') for c in node['check_ids']),f"{node['id']}: completion checks not satisfied")
    for c in checks.values():
        for r in c['requirement_ids']: need(r in reqs,f"{c['id']}: unknown requirement {r}")
        need(c['command'] is None or c['command_basis'] is not None,f"{c['id']}: command needs observed basis")
        need(c['status']!='blocked' or bool(c['blockers']),f"{c['id']}: blocked check needs blockers")
        need(c['status']!='not_applicable' or bool(c['not_applicable_reason']),f"{c['id']}: exclusion requires reason")
        need(c['status']!='passed' or not c['blockers'],f"{c['id']}: passed check has blockers")
        previous_attempt_end=None
        failed_observations={}
        for a in c['attempts']:
            attempt_times=[]
            for eid in a['evidence_ids']:
                e=evidence.get(eid)
                need(e is not None,f"{c['id']}: unknown evidence {eid}")
                if e:
                    need(e['check_id']==c['id'] and e['result']==a['status'],f"{c['id']}: evidence result/owner mismatch {eid}")
                    observed=datetime.fromisoformat(e['observed_at'].replace('Z','+00:00'))
                    attempt_times.append(observed)
                    binding=(e['subject_revision'],e['input_digest'])
                    if a['status']=='passed' and binding in failed_observations:
                        need(observed>failed_observations[binding],f"{c['id']}: passing recheck must be observed after prior failure or blocked attempt")
                    elif a['status'] in ('failed','blocked'):
                        failed_observations[binding]=max(observed,failed_observations.get(binding,observed))
            if attempt_times:
                if previous_attempt_end is not None:
                    need(min(attempt_times)>=previous_attempt_end,f"{c['id']}: check attempts are not in observation chronology")
                previous_attempt_end=max(attempt_times)
        if c['status'] in ('passed','failed'):
            need(bool(c['attempts']) and c['attempts'][-1]['status']==c['status'],f"{c['id']}: latest evidenced attempt must match status")
        if c['status'] in ('passed','failed') and c['attempts']:
            for eid in c['attempts'][-1]['evidence_ids']:
                if eid in evidence: current(evidence[eid])
        if c['status']=='planned': need(not c['attempts'],f"{c['id']}: planned check cannot have execution attempts")
    for r in reqs.values():
        active=r['disposition']=='in_scope' or (r['disposition']=='conditional' and r['decision']=='selected')
        need(not active or bool(r['task_ids']),f"{r['id']}: active requirement has no tasks")
        need(active or not r['task_ids'],f"{r['id']}: excluded/unresolved/unselected requirement schedules work")
        if r['disposition']=='conditional':
            need(r['condition'] is not None and r['decision']!='not_applicable',f"{r['id']}: conditional needs condition and decision")
            if r['decision']!='pending': need(r['decision_basis'] is not None,f"{r['id']}: resolved condition needs decision basis")
        else: need(r['decision']=='not_applicable',f"{r['id']}: nonconditional decision must be not_applicable")
        for tid in r['task_ids']:
            need(tid in task_map,f"{r['id']}: unknown task {tid}")
            if tid in task_map: need(r['id'] in task_map[tid]['requirement_ids'],f"{r['id']}: task coverage is not reciprocal")
        if active: need(any(r['id'] in c['requirement_ids'] and c['status']!='not_applicable' for c in checks.values()),f"{r['id']}: no applicable acceptance check")
    for d in plan['decisions']:
        need((d['status']=='resolved')==(d['resolution'] is not None),f"{d['id']}: decision resolution/status mismatch")
    for t in tasks:
        for r in t['requirement_ids']:
            need(r in reqs,f"{t['id']}: unknown requirement {r}")
            if r in reqs: need(t['id'] in reqs[r]['task_ids'],f"{t['id']}: requirement coverage is not reciprocal")
        for r in t['requirement_ids']:
            need(any(cid in checks and r in checks[cid]['requirement_ids'] and checks[cid]['status']!='not_applicable' for cid in t['check_ids']),f"{t['id']}: no applicable linked check for {r}")
        for dep in t['depends_on']:
            if dep in task_phase: need(phase_pos[task_phase[dep]]<=phase_pos[task_phase[t['id']]],f"{t['id']}: dependency in later phase")
        for eid in t['completion_evidence_ids']:
            e=evidence.get(eid)
            need(e is not None and e['task_id']==t['id'] and e['result']=='completed',f"{t['id']}: invalid completion evidence {eid}")
        if t['status']=='completed':
            need(bool(t['completion_evidence_ids']),f"{t['id']}: no completion evidence")
            for eid in t['completion_evidence_ids']:
                if eid in evidence: current(evidence[eid])
    for group in (versions, phases):
        order={n['id']:i for i,n in enumerate(group)}
        for n in group:
            for dep in n['depends_on']:
                if dep in order: need(order[dep]<order[n['id']],f"{n['id']}: version/phase dependency must precede it in delivery order")
    for i,p in enumerate(phases):
        g=p['investigation_gate']; reviews=g['phase_reviews']; review_ids=[r['phase_id'] for r in reviews]
        need(len(review_ids)==len(set(review_ids)),f"{g['id']}: duplicate phase reviews")
        need(set(review_ids)=={x['id'] for x in phases[:i+1]},f"{g['id']}: must review current and every prior phase for regression applicability")
        for r in reviews:
            if r['phase_id']==p['id']: need(r['applicability']=='applicable',f"{g['id']}: current phase cannot be excluded")
            need((r['applicability']=='applicable')==bool(r['check_ids']),f"{g['id']}: applicable review needs checks; excluded review has none")
            for cid in r['check_ids']: need(cid in checks,f"{g['id']}: unknown check {cid}")
            if r['phase_id'] in phase_map and r['applicability']=='applicable':
                need(bool(set(r['check_ids']) & set(phase_map[r['phase_id']]['check_ids'])),f"{g['id']}: review must include a check linked to reviewed phase")
        current_review=next((r for r in reviews if r['phase_id']==p['id']),None)
        required={c for c in p['check_ids'] if c in checks and checks[c]['status']!='not_applicable'}
        need(bool(required),f"{p['id']}: phase needs an applicable check")
        if current_review: need(required<=set(current_review['check_ids']),f"{g['id']}: current review omits phase checks")
        need(all(set(t['check_ids'])<=set(p['check_ids']) for t in p['tasks']),f"{p['id']}: phase checks must include every task check")
        if any(t['status'] in ('in_progress','completed') for t in p['tasks']):
            need(p['status'] in ('blocked','in_progress','completed'),f"{p['id']}: parent status contradicts started tasks")
        gc={cid for r in reviews if r['applicability']=='applicable' for cid in r['check_ids']}
        if g['status']=='passed':
            need(not g['blockers'],f"{g['id']}: passed gate has blockers")
            need(all(cid in checks and checks[cid]['status']=='passed' for cid in gc),f"{g['id']}: gate lacks passing evidence for applicable checks")
            need(all(t['status']=='completed' for t in p['tasks']),f"{g['id']}: tasks incomplete")
            completed_times=[datetime.fromisoformat(evidence[eid]['observed_at'].replace('Z','+00:00')) for t in p['tasks'] for eid in t['completion_evidence_ids'] if eid in evidence]
            for cid in gc:
                if cid in checks and checks[cid]['attempts']:
                    for eid in checks[cid]['attempts'][-1]['evidence_ids']:
                        if eid in evidence and completed_times:
                            observed=datetime.fromisoformat(evidence[eid]['observed_at'].replace('Z','+00:00'))
                            need(observed>=max(completed_times),f"{g['id']}: investigation evidence predates current phase task completion")
        if g['status']=='blocked': need(bool(g['blockers']),f"{g['id']}: blocked gate needs blockers")
        if g['status']=='failed': need(any(cid in checks and checks[cid]['status']=='failed' for cid in gc),f"{g['id']}: failed gate needs failed check")
        if p['status']=='completed': need(g['status']=='passed',f"{p['id']}: phase completed before gate passed")
        started=p['status'] in ('in_progress','completed') or g['status']=='passed' or any(t['status'] in ('in_progress','completed') for t in p['tasks'])
        if started: need(all(prev['status']=='completed' and prev['investigation_gate']['status']=='passed' for prev in phases[:i]),f"{p['id']}: progression before prior gates completed")
    for vi,v in enumerate(versions):
        advancing=v['status'] in ('in_progress','completed') or any(p['status'] in ('in_progress','completed') or p['investigation_gate']['status']=='passed' or any(t['status'] in ('in_progress','completed') for t in p['tasks']) for p in v['phases'])
        if advancing:
            need(all(previous['status']=='completed' for previous in versions[:vi]),f"{v['id']}: progression before prior versions and their release checks completed")
        if any(p['status'] in ('in_progress','completed') for p in v['phases']):
            need(v['status'] in ('blocked','in_progress','completed'),f"{v['id']}: parent status contradicts started phases")
        if v['status']=='completed': need(all(p['status']=='completed' for p in v['phases']),f"{v['id']}: version contains incomplete phases")
    if plan['mode']=='execution_tracking': need(plan['execution_revision'] is not None,'Execution tracking requires an observed execution_revision')
    if planning or plan['mode']=='planning':
        need(plan['mode']=='planning','Planning-only validation requires planning mode')
        need(plan['execution_revision'] is None and not evidence,'Planning cannot claim execution revision or evidence')
        need(all(n['status'] in ('planned','blocked') for n in levels),'Planning cannot mark work started or completed')
        need(all(p['investigation_gate']['status'] in ('planned','blocked') for p in phases),'Planning cannot claim gates executed')
        need(all(c['status'] in ('planned','blocked','not_applicable') and not c['attempts'] for c in checks.values()),'Planning cannot claim check execution')
        need(all(not t['completion_evidence_ids'] for t in tasks),'Planning cannot include completion evidence')
    return sorted(set(errors))

def strict_object(pairs):
    result={}
    for key,value in pairs:
        if key in result: raise ValueError(f'Duplicate JSON key: {key}')
        result[key]=value
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan',type=Path); parser.add_argument('--planning',action='store_true')
    parser.add_argument('--srs',type=Path,help='Verify exact source bytes against bound source.sha256')
    parser.add_argument('--print-input-digest',action='store_true')
    args=parser.parse_args()
    try:
        plan=json.loads(args.plan.read_text(encoding='utf-8'), object_pairs_hook=strict_object, parse_constant=lambda v: (_ for _ in ()).throw(ValueError(f'Invalid JSON constant: {v}')))
        errors=validate(plan,args.planning)
        if args.srs and isinstance(plan,dict) and hashlib.sha256(args.srs.read_bytes()).hexdigest()!=plan.get('source',{}).get('sha256'): errors.append('Source SRS bytes do not match source.sha256')
        if errors:
            for error in errors: print('ERROR: '+error,file=sys.stderr)
            return 1
        if args.print_input_digest: print(input_digest(plan))
        else: print('VALID: structure and semantic invariants only; evidence authenticity and SRS completeness require review.')
        return 0
    except (OSError,ValueError,TypeError) as e:
        print(f'ERROR: {e}',file=sys.stderr); return 2
if __name__=='__main__': sys.exit(main())
