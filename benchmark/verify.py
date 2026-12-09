#!/usr/bin/env python3
"""Validate this evidence export against the published numerical dataset. Standard library only."""
import csv, hashlib, json
from collections import Counter
from pathlib import Path
B=Path(__file__).resolve().parent
ROOT=B.parent
T=('t1','t2','t3','t3r')
S={'standard':'COMPLETE_USABLE','commercial':'FULLY_FULFILLED_ON_FACE'}
def require(ok,msg):
    if not ok: raise ValueError(msg)
def read(name):
    with (B/name).open(encoding='utf-8') as f: return [json.loads(line) for line in f]
def keyed(rows, keys):
    out={tuple(r[k] for k in keys):r for r in rows}
    require(len(out)==len(rows),'Duplicate evidence key')
    return out
manifest=json.loads((B/'manifests'/'files.sha256.json').read_text())
for name,h in manifest.items():
    require(hashlib.sha256((B/name).read_bytes()).hexdigest()==h, 'File hash mismatch: '+name)
with (ROOT/'data'/'case_results.csv').open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
require(len(rows)==5382,'Expected 5382 numerical records')
ix=keyed(rows,('test','case_id','system'))
original={}; seen=set(); case_total=0; refs_total=0; failures=0
for t in T:
    cases=keyed(read(f'requests/{t}.jsonl'),('case_id',))
    reqs=keyed(read(f'requirements/{t}.jsonl'),('case_id',))
    refs=keyed(read(f'references/{t}.jsonl'),('case_id',))
    responses=keyed(read(f'responses/{t}.jsonl'),('case_id','system'))
    assessments=keyed(read(f'assessments/{t}.jsonl'),('case_id','system'))
    require(len(cases)==299 and cases.keys()==reqs.keys()==refs.keys(),t+': case coverage')
    require(Counter(c['suite'] for c in cases.values())=={'standard':253,'commercial':46},t+': suite coverage')
    require(responses.keys()==assessments.keys(),t+': response/assessment coverage')
    require(len(responses)==(1196 if t in ('t1','t2') else 1495),t+': response count')
    case_total+=len(cases)
    refs_total+=sum(len(x['reference_evidence']) for x in refs.values())
    for (cid,),c in cases.items():
        require(c['request']==original.setdefault(cid,c['request']),t+': request drift '+cid)
    for (cid,sys),r in responses.items():
        k=(t,cid,sys); seen.add(k); c=ix[k]; g=assessments[cid,sys]['grade']; q=reqs[cid,]
        require(g['answer_id']==r['answer_id'],str(k)+': answer ID')
        require(c['answer_sha256']==r['original_answer_sha256']==g['answer_integrity_sha256'],str(k)+': original answer hash metadata')
        require(c['requirement_sha256']==g['requirements_integrity_sha256']==q['requirements_integrity_sha256'],str(k)+': requirement hash metadata')
        require(c['verdict']==g['case_verdict'] and c['suite']==g['suite'],str(k)+': verdict')
        require(int(c['success'])==int(g['case_verdict']==S[c['suite']]),str(k)+': success')
        require(int(c['complete_delivery'])==int(g['complete_delivery']),str(k)+': complete delivery')
        require(int(c['http_status'])==r['http_status'],str(k)+': HTTP status')
        failures+=r['http_status']!=200
        rv=g['requirement_verdicts']; vc=Counter(x['factual_verification_status'] for x in rv)
        require({x['requirement_id'] for x in rv}=={x['requirement_id'] for x in q['contract']['requirements']},str(k)+': requirement IDs')
        checks={'requirements':len(rv),'usable_requirements':sum(x['usable_credit'] or 0 for x in rv),'verified_requirements':vc['INDEPENDENTLY_VERIFIED'],'unverified_requirements':vc['UNVERIFIED_NOT_CONTRADICTED'],'incorrect_requirements':vc['DEMONSTRABLY_INCORRECT'],'contradicted_requirements':vc['CONTRADICTED_UNRESOLVED'],'not_applicable_requirements':vc['NOT_APPLICABLE']}
        checks['verified_success']=int(int(c['success']) and checks['verified_requirements']>0 and checks['verified_requirements']+checks['not_applicable_requirements']==len(rv))
        for name,v in checks.items(): require(int(c[name])==v,str(k)+': '+name)
    print(f'{t}: {len(cases)} requests; {len(responses)} responses and assessments matched')
require(seen==set(ix) and len(original)==299 and case_total==1196 and refs_total==2528 and failures==8,'Global coverage mismatch')
print(f'PASS: {len(seen):,} evidence records match the numerical dataset; {refs_total:,} archived reference entries; {failures} non-200 executions retained.')
print('The script checks export integrity and recorded assessments; original answer hashes identify archived records, not the bytes of the publication projection.')
