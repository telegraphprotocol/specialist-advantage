"""Offline integration tests; mock grades are synthetic and never research results."""
import collections
import csv
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest
from types import SimpleNamespace

import regrade
from research_runner import common as c


def mock_grade(packet):
    return {**{k:packet[k] for k in ('case_id','answer_id','requirements_integrity_sha256')},
            'rubric_version':'1.0','requirement_verdicts':[
                {'requirement_id':r['requirement_id'],'delivery_status':'NOT_DELIVERED','usable_fulfilment_status':'MISSING',
                 'factual_verification_status':'NOT_APPLICABLE','answer_evidence':[],'reference_ids':[],
                 'justification':'Synthetic test fixture, not a grade.','verified_subclaims':[],'uncertainties':[]}
                for r in packet['locked_contract']['requirements']],
            'case_verdict':'PARTIAL' if packet['suite']=='standard' else 'PARTIALLY_FULFILLED','potential_success':False,
            'commercial_decision':{'conditional_policy_verdict':'NOT_APPLICABLE','real_world_verification':'NOT_APPLICABLE','delivered_decision':'','justification':'Synthetic test fixture.'},
            'commercial_usability':'Synthetic test fixture.','material_errors':[],'material_omissions':['Synthetic test fixture.'],
            'material_contradictions':[],'unresolved_uncertainties':[],'remaining_consumer_work':[],
            'remaining_evaluator_work':[],'justification':'Synthetic test fixture, not an actual grade.'}


class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass

    def do_POST(self):
        body=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        self.server.calls.append((self.path,body))
        if self.server.mode=='http':
            self.send_error(429)
            return
        messages=body['messages']
        if len(messages)==2:
            packet=json.loads(messages[1]['content'])
            if set(packet)&{'system','grade','prior_grade','original_assessment'}:
                self.send_error(400)
                return
            grade=mock_grade(packet)
            if self.server.mode=='invalid':
                grade['answer_id']='wrong'
            content=json.dumps(grade)
        else:
            content='Synthetic candidate response, not benchmark evidence.'
        reply={'id':'mock-id','model':'mock-model','usage':{'prompt_tokens':100,'completion_tokens':50,'total_tokens':150},
               'choices':[{'message':{'content':content},'finish_reason':'length' if self.server.mode=='truncated' else 'stop'}]}
        payload=json.dumps(reply).encode()
        self.send_response(200)
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(payload)))
        self.end_headers();self.wfile.write(payload)


class RunnerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.validator,cls.req_validator=regrade.validators()
        cls.items=regrade.load_items(SimpleNamespace(test='all',suite=None,case=None,system=None),cls.req_validator)
        cls.server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        cls.server.calls=[];cls.server.mode='good'
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
        cls.url=f'http://127.0.0.1:{cls.server.server_port}/v1'

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown();cls.server.server_close();cls.thread.join()

    def test_all_packets(self):
        self.assertEqual(len(self.items),5382)
        self.assertEqual(sum(i['http_status']!=200 for i in self.items),8)
        self.assertEqual(len({(i['test'],i['case_id'],i['system']) for i in self.items}),5382)
        for i in self.items:
            p=i['packet']
            self.assertNotIn('system',p);self.assertNotIn('grade',p)
            self.assertEqual(i['packet_sha256'],c.digest(p))
            regrade.validate_grade(i,mock_grade(p),self.validator)

    def test_original_metrics_reconcile(self):
        with (c.ROOT/'data/case_results.csv').open() as f:
            csv_rows={(r['test'],r['case_id'],r['system']):r for r in csv.DictReader(f)}
        count=0
        for t in c.TESTS:
            for row in c.records('assessments',t):
                g=row['grade']; old=csv_rows[t,row['case_id'],row['system']]
                for k,v in regrade.metrics(g,g['suite']).items():
                    if k in old:
                        self.assertEqual(int(old[k]),v,(t,row['case_id'],row['system'],k))
                self.assertEqual(int(old['policy_verdict']=='CORRECT'),regrade.metrics(g,g['suite'])['policy_correct'])
                count+=1
        self.assertEqual(count,5382)

    def test_validation(self):
        i=self.items[0];g=mock_grade(i['packet']);g['answer_id']='wrong'
        with self.assertRaises(c.ModelError):regrade.validate_grade(i,g,self.validator)
        g=mock_grade(i['packet']);g['requirement_verdicts'][0]['reference_ids']=['made-up']
        with self.assertRaises(c.ModelError):regrade.validate_grade(i,g,self.validator)
        g=mock_grade(i['packet']);g['case_verdict']=regrade.SUCCESS[i['suite']]
        with self.assertRaises(c.ModelError):regrade.validate_grade(i,g,self.validator)
        g=mock_grade(i['packet']);g['requirement_verdicts'].append(g['requirement_verdicts'][0])
        with self.assertRaises(c.ModelError):regrade.validate_grade(i,g,self.validator)
        with self.assertRaises(c.ModelError):regrade.parse_json('{"a":1,"a":2}')
        with self.assertRaises(c.ModelError):regrade.parse_json('{"a":NaN}')

    def cli(self,script,out,*args,expected=0):
        cmd=[sys.executable,str(c.ROOT/script),'--test','t3r','--case','CH01','--execute','--model','mock-model','--base-url',self.url,'--no-auth','--out',str(out),*args]
        result=subprocess.run(cmd,cwd=c.ROOT,capture_output=True,text=True,timeout=60)
        self.assertEqual(result.returncode,expected,result.stdout+'\n'+result.stderr)
        return result

    def test_regrade_http_resume_and_comparison(self):
        self.server.mode='good'
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp)/'run';start=len(self.server.calls)
            self.cli('regrade.py',out,'--max-requests','2','--workers','2',expected=2)
            report=c.read_json(out/'comparison.json');self.assertEqual(report['assessed'],2);self.assertFalse(report['complete_selected_coverage'])
            self.cli('regrade.py',out,'--workers','3')
            self.assertEqual(len(self.server.calls)-start,5)
            report=c.read_json(out/'comparison.json');self.assertEqual(report['assessed'],5);self.assertTrue(report['complete_selected_coverage'])
            self.cli('regrade.py',out)
            self.assertEqual(len(self.server.calls)-start,5)
            self.cli('regrade.py',out,'--temperature','0',expected=1)
            for _,body in self.server.calls[start:]:
                self.assertEqual(len(body['messages']),2)
                packet=json.loads(body['messages'][1]['content']);self.assertEqual(packet['case_id'],'CH01')
                self.assertNotIn('system',packet);self.assertNotIn('grade',packet)

    def test_invalid_and_truncated_and_http_failures(self):
        with tempfile.TemporaryDirectory() as temp:
            for mode in ('invalid','truncated','http'):
                self.server.mode=mode;out=Path(temp)/mode
                self.cli('regrade.py',out,'--system','CLAUDE',expected=2)
                self.assertEqual(len(list((out/'records').glob('*.json'))),0)
                self.assertEqual(len(list((out/'errors').glob('*.json'))),1)
                self.assertEqual(c.read_json(out/'comparison.json')['assessed'],0)
            self.server.mode='good';self.cli('regrade.py',Path(temp)/'invalid','--system','CLAUDE')
            self.assertEqual(len(list((Path(temp)/'invalid'/'errors').glob('*.json'))),0)

    def test_original_non200_is_graded(self):
        self.server.mode='good'
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp)/'run'
            self.cli('regrade.py',out,'--case','S1-FX-013','--system','TELEGRAPH')
            packets=[json.loads(b['messages'][1]['content']) for _,b in self.server.calls if len(b['messages'])==2]
            self.assertTrue(any(p['case_id']=='S1-FX-013' and p['http_status']==400 for p in packets))

    def test_candidate_exact_request(self):
        self.server.mode='good'
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp)/'candidate';self.cli('run_benchmark.py',out)
            _,body=self.server.calls[-1]
            original=next(r for r in c.records('requests','t3r') if r['case_id']=='CH01')
            self.assertEqual(body['messages'],[{'role':'user','content':original['request']}])
            self.assertEqual(c.read_json(out/'summary.json')['completed'],1)
            self.assertNotIn('grade',c.read_json(next((out/'records').glob('*.json'))))

if __name__=='__main__':unittest.main()
