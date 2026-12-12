#!/usr/bin/env python3
"""Run original request strings against a new OpenAI-compatible standalone model.
This is a new experiment, NOT a historical replay or a reproduction of Test 2 tools.
"""
import os
import sys
from pathlib import Path
from research_runner import common as c


def main(argv=None):
    p = c.parser(__doc__)
    a = p.parse_args(argv)
    if a.test == 'all':
        p.error('Choose one original execution as the request source; requests are shared, contracts can differ.')
    if a.json_mode:
        p.error('Do not force JSON mode on benchmark answers; original consumer request is the only prompt.')
    config = c.settings(a)
    c.verify_archive()
    items = [{'test': a.test, 'case_id': cid, 'suite': row['suite'], 'system': 'CANDIDATE', 'request': row['request'], 'request_sha256': c.digest(row['request'])}
             for cid, row in c.choose_cases(a, a.test).items()]
    c.plan(items)
    if a.dry_run:
        return 0
    manifest = {'kind': 'new_standalone_candidate', 'format_version': 1, 'model_configuration': config,
                'conditions': 'Original request string only; no tools, no historical reference reuse; new observation windows. Not a matched historical comparison.',
                'source_files': c.file_hashes([Path(__file__).resolve(), c.ROOT/'research_runner/common.py', c.ROOT/'benchmark/manifests/files.sha256.json']),
                'selection': [{k:i[k] for k in ('test','case_id','request_sha256')} for i in items]}
    client = c.Client(config, None if a.no_auth else os.environ[a.api_key_env])
    def worker(i):
        text, meta = client.call([{'role':'user','content':i['request']}], allow_length=True)
        output = {'answer': text}
        return {**{k:i[k] for k in ('test','case_id','suite','system','request_sha256')}, 'answer_id': c.digest([i['case_id'], meta, output]),
                'consumer_output': output, 'consumer_output_sha256': c.digest(output), 'http_status':200, 'model_metadata':meta,
                'observation_window': meta['started_at']+' .. '+meta['finished_at']}
    def validate_saved(i,r):
        if any(r[k]!=i[k] for k in ('test','case_id','suite','system','request_sha256')) or c.digest(r['consumer_output'])!=r['consumer_output_sha256']:
            raise c.ModelError('Saved candidate record does not match input')
    with c.run_directory(a.out,manifest) as path:
        done = c.execute_items(path,items,a,worker,validate_saved)
        c.atomic_json(path/'summary.json',{'selected':len(items),'completed':len(done),'complete_selected_coverage':len(items)==len(done),
            'note':'New standalone answers only; collect contemporaneous independent evidence and lock the applicable grading contracts before assessing them. API failures remain separately logged and are not scored or removed from selected coverage.'})
        print(f'{len(done)}/{len(items)} candidate answers saved to {path}')
        return 0 if len(done)==len(items) else 2

if __name__=='__main__':
    try:
        sys.exit(main())
    except (ValueError,c.ModelError,OSError) as exc:
        print(f'ERROR: {exc}',file=sys.stderr)
        sys.exit(1)
