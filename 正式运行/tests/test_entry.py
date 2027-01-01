"""Worker resume and per-lane method verification regressions."""
import hashlib
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import run

class Entry(unittest.TestCase):
    def test_old_count_configuration_migrates_to_open_registration(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            (root/'SOURCE.json').write_text(json.dumps({'source_commit':'fixture'}))
            assignment={'base_seq':289,'lanes':[]}
            old={'schema':1,'base_seq':289,'base_db':'rolling/research/A_rolling/state/knowledge.sqlite',
                 'method_root':'rolling','source_commit':'fixture','researchers':4,'lanes':[]}
            (root/'workspace.json').write_text(json.dumps(old))
            with patch.object(run,'lane_module',return_value=SimpleNamespace(init=lambda *a,**k:assignment)):
                configured=run.configure(root,200)
            self.assertNotIn('researchers',configured)
            self.assertEqual(configured['researcher_registration'],'open')

    def test_invalid_worker_count_does_not_prepare_lanes(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            with self.assertRaises(ValueError):run.configure(root,200,0)
            self.assertFalse((root/'lanes').exists())

    def test_resume_routes_actual_task(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            (root/'workspace.json').write_text(json.dumps({'researchers':4}))
            active={'task':13,'stage':'author','owner':'actual-session','revision':2}
            with patch.object(run,'invoke',return_value=SimpleNamespace(stdout=json.dumps({'active':active}))):
                result=run.enter(root,'研究者 1')
            self.assertEqual(result['active'],active)
            self.assertIn('packet 13',result['commands'][0])
            self.assertNotIn('take',result['commands'][0])
            with patch.object(run,'invoke',return_value=SimpleNamespace(stdout=json.dumps({'active':None}))):
                joined=run.enter(root,'研究者1000000')
            self.assertEqual(joined['slot'],1000000)
            self.assertIn('--slot 1000000',joined['commands'][-1])

    def test_verification_checks_lane_methods_and_runtime(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            method='research/A_rolling/prompts/common.md'
            runtime=['AGENTS.md','START_HERE.md','RUN_A.md','research/A_rolling/DATA_TOOLS.md',
                     'research/A_rolling/knowledge.py','research/A_rolling/packet.py','research/A_rolling/refresh_context.py']
            for directory in ['rolling','lanes/rolling-1']:
                for name in [method,*runtime]:
                    p=root/directory/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('original')
                with sqlite3.connect(root/directory/'knowledge.sqlite') as db:
                    db.execute('CREATE TABLE rounds(seq INTEGER)');db.execute('INSERT INTO rounds VALUES(280)')
            (root/'SOURCE.json').write_text(json.dumps({'method_files':{method:hashlib.sha256(b'original').hexdigest()}}))
            (root/'workspace.json').write_text(json.dumps({'base_db':'rolling/knowledge.sqlite','lanes':[
                {'id':'rolling-1','root':'lanes/rolling-1','db':'lanes/rolling-1/knowledge.sqlite'}]}))
            with patch.object(run,'lane_module',return_value=SimpleNamespace(status=lambda _:{})):
                self.assertTrue(run.verify(root)['ok'])
                path=root/'lanes/rolling-1'/method;path.write_text('modified')
                self.assertFalse(run.verify(root)['ok'])
                path.write_text('original')
                (root/'lanes/rolling-1/RUN_A.md').write_text('different')
                self.assertFalse(run.verify(root)['ok'])

if __name__=='__main__':unittest.main()
