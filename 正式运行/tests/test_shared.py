"""Cross-lane end-to-end plumbing tests with synthetic records, never model output."""
import json
from contextlib import closing
from pathlib import Path
import shutil
import sqlite3
import tempfile
import unittest

from test_lanes import ROOT, small_database, synthetic_round, lanes, k, packet
from research import engine
from research.catalog import Catalog
import run as entry

class Shared(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        shutil.copytree(ROOT/'rolling',self.root/'rolling',ignore=lanes.IGNORE)
        base=self.root/'rolling'/lanes.DB;base.parent.mkdir(parents=True)
        small_database(base)
        self.plan=lanes.init(self.root,2)
        (self.root/'research').mkdir()
        for name in ('catalog.py','engine.py','experiments.py','__init__.py'):
            shutil.copy2(ROOT/'research'/name,self.root/'research'/name)
        shutil.copytree(ROOT/'research/prompts',self.root/'research/prompts')
        for name in ('run.py','lanes.py','SOURCE.json','METHODS.json'):
            shutil.copy2(ROOT/name,self.root/name)
        k.save(self.root/'workspace.json',dict(base_seq=self.plan['base_seq'],base_db='rolling/'+lanes.DB.as_posix(),method_root='rolling',researchers=4,lanes=self.plan['lanes']))
        self.p=engine.parser()

    def cli(self,*args):
        return engine.run(self.p.parse_args(['--root',str(self.root),*map(str,args)]))

    def send(self,op,task,session,content):
        file=self.root/'fixture.txt'
        file.write_text(content if isinstance(content,str) else json.dumps(content,ensure_ascii=False),encoding='utf-8')
        return self.cli(op,task,'--session',session,'--file',file)

    def take(self,role,task,session):
        return self.cli('take','--role',role,'--task',task,'--session',session,'--model','synthetic-test')

    def lane_commit(self,n,title,external='',extra_observation=False):
        lane=self.plan['lanes'][n-1];repo=self.root/lane['root']
        with closing(k.connect(repo/lanes.DB,True)) as db:
            dest=repo/f'test-run-{k.latest(db)+1}'
            inp=synthetic_round(db,dest)
            source=f"[src:{inp['thread']}#text:0001]"
            body=title+' '+source+' '+external
            text=(dest/'research.md').read_text().replace('<!-- research-complete -->',body+'\n<!-- research-complete -->')
            (dest/'research.md').write_text(text,encoding='utf-8')
            d=dict(reports=[dict(ref='@report',title=title,body=body)],claims=[dict(ref='@claim',title=title,summary=title,report='@report')],semantic_records=[dict(id='finding',kind='finding',text=body,reports=['@report'],claims=['@claim'])],promotion_audit=[dict(semantic_ids=['finding'],disposition='new_claim',claim_refs=['@claim'],rationale='fixture',evidence=[source])])
            if extra_observation:d['observations']=[dict(ref='@independent',text='独立观察 [src:T-0#text:0001]')]
            k.save(dest/'decision.json',d)
            packet.build(repo,dest,'review','formal',dest/'packets/review',db=repo/lanes.DB)
            receipt=k.commit(db,dest)
            return dict(report=lane['id']+':'+receipt['reports'][0],claim=lane['id']+':'+receipt['claims'][0],semantic=f"{lane['id']}:{inp['seq']}:finding",source=source,seq=inp['seq'],repo=repo)

    def test_local_claim_citation_survives_verify_and_trace(self):
        first=self.lane_commit(1,'第一轮')
        local=first['claim'].split(':',1)[1]
        second=self.lane_commit(1,'第二轮',f'[claim:{local}]')
        with Catalog(self.root) as cat:
            self.assertIn(first['claim'],[x['ref'] for x in cat.trace(second['report'])['knowledge_refs']])
        with closing(k.connect(first['repo']/lanes.DB)) as db:
            refs=k.records(db,'SELECT kind,ref FROM external_dependencies')
            self.assertIn(dict(kind='claim',ref=first['claim']),refs)
        self.cli('sync')
        result=entry.verify(self.root)
        self.assertTrue(result['ok'],result)

    def test_revised_research_cannot_be_closed_as_intake(self):
        self.cli('sync')
        first=self.lane_commit(1,'主题材料')
        self.cli('sync')
        task=self.cli('propose','--session','coord','--topic','待检验专题','--refs',first['semantic'])['task']
        self.take('author',task,'author')
        self.send('first',task,'author',first['source'])
        draft=dict(question='待检验专题',report=dict(title='主题稿',body=first['source']),claims=[])
        self.send('draft',task,'author',draft)
        self.take('reviewer',task,'reviewer')
        self.send('first',task,'reviewer',first['source'])
        self.send('compare',task,'reviewer','独立比较')
        self.send('review',task,'reviewer',dict(verdict='revise',feedback='继续核对原件'))
        with self.assertRaises(ValueError):self.send('close',task,'coord',first['source'])
        with engine.state(self.root) as db:
            self.assertEqual(engine.current(db,task)['state'],'author_pool')

    def test_cross_lane_publication_focus_and_return_flow(self):
        self.cli('sync')
        first=self.lane_commit(1,'第一队条件关系',extra_observation=True)
        second=self.lane_commit(2,'第二队继承',f"[report:{first['report']}] [claim:{first['claim']}]")
        with Catalog(self.root) as cat:
            self.assertIn(first['report'],cat.show('report',second['report'])['dependencies'])
            self.assertIn(first['report'],cat.trace(second['report'])['dependencies_including_root'])
            self.assertEqual({b['thread'] for b in cat.trace(second['report'])['original_blocks']},{'T-3','T-4'})
            extra=cat.additional[f"extra:rolling-1:{first['seq']}"]
            self.assertEqual(len(extra['observations']),1)
            self.assertEqual(extra['changed_reports'],[])
            self.assertIn(first['claim'],cat.semantic(second['semantic'])['links']['claim'])
        # No explicit sync needed before claiming new materials.
        status=self.cli('sync')
        task=self.cli('propose','--session','coord','--topic','共同条件比较','--refs',first['semantic'],second['semantic'])['task']
        self.take('author',task,'author')
        initial=self.cli('packet',task,'--session','author')
        self.assertIn('method',initial);self.assertNotIn('common_knowledge',initial)
        self.send('first',task,'author',first['source'])
        continuation=self.cli('packet',task,'--session','author')
        self.assertNotIn('method',continuation)
        self.assertIn('method',self.cli('packet',task,'--session','author','--resume'))
        self.cli('focus',task,'--session','author','--topic','对照两队条件','--refs',first['semantic'],second['semantic'])
        draft=dict(question='共同关系',report=dict(title='蜂群共同认识',body=first['source']+second['source']+f" [report:{first['report']}] [report:{second['report']}]"),claims=[dict(title='共同条件',summary='合并比较',parent=first['claim'])])
        self.send('draft',task,'author',draft)
        self.take('reviewer',task,'reviewer')
        review_first=self.cli('packet',task,'--session','reviewer')
        self.assertNotIn('蜂群共同认识',str(review_first))
        self.send('first',task,'reviewer',second['source'])
        self.assertNotIn('history',self.cli('packet',task,'--session','reviewer'))
        self.send('compare',task,'reviewer','独立判断')
        self.assertIn('蜂群共同认识',str(self.cli('packet',task,'--session','reviewer')['history']))
        self.send('review',task,'reviewer',dict(verdict='accept',feedback='fixture',final=draft))
        result=self.send('publish',task,'coord','fixture publication')
        with Catalog(self.root) as cat:
            self.assertEqual(cat.search('report','蜂群共同认识')[0]['ref'],result['report'])
            self.assertIn(result['claims'][0],{x['ref'] for x in cat.lineage('claim',first['claim'])['versions']})
            self.assertIn(first['report'],cat.trace(result['report'])['dependencies_including_root'])
        # New formal first-read never carries other agents' conclusions; continuation does.
        third_repo=self.root/self.plan['lanes'][2]['root']
        with closing(k.connect(third_repo/lanes.DB,True)) as db:
            probe=third_repo/'probe'
            k.prepare_round(db,probe)
            folder=probe/'packets/research'
            packet.build(third_repo,probe,'research','formal',folder,db=third_repo/lanes.DB)
            self.assertNotIn('蜂群共同认识',(folder/'first_read.md').read_text())
            self.assertIn('蜂群共同认识',(folder/'context.md').read_text())
        third=self.lane_commit(3,'第三队接续',f"[report:{result['report']}] [claim:{result['claims'][0]}]")
        with Catalog(self.root) as cat:
            self.assertIn(result['report'],cat.show('report',third['report'])['dependencies'])
            self.assertIn(first['report'],cat.trace(third['report'])['dependencies_including_root'])
            self.assertIn(third['report'],{x['ref'] for x in cat.index()['updates']})
        with closing(k.connect(third['repo']/lanes.DB)) as db:
            refs=k.records(db,'SELECT kind,ref FROM external_dependencies')
            self.assertIn(dict(kind='report',ref=result['report']),refs)
            self.assertIn(first['report'],{x['ref'] for x in k.trace(db,third['report'].split(':',1)[1])['dependencies_including_root']})
        self.assertTrue(entry.verify(self.root)['ok'])

    def test_focus_preserves_primary_and_backup_restore(self):
        self.lane_commit(1,'首队',extra_observation=True)
        self.lane_commit(2,'二队')
        self.cli('sync','--batch',8)
        with engine.state(self.root) as db:
            row=db.execute('SELECT task,count(*) n FROM inputs WHERE primary_batch=1 GROUP BY task HAVING n>1').fetchone()
            self.assertIsNotNone(row)
            task=row['task'];keys=engine.refs(db,task)
        self.take('author',task,'author')
        with Catalog(self.root) as cat:
            thread=cat.material(keys[0])['threads'][0]
        self.send('first',task,'author',f'[src:{thread}#text:0001]')
        focus=self.cli('focus',task,'--session','author','--topic','只做一个问题','--refs',keys[0])
        self.assertTrue(focus['returned_tasks'])
        with engine.state(self.root) as db:
            self.assertEqual(engine.refs(db,task),keys[:1])
            all_refs={r[0] for r in db.execute('SELECT ref FROM inputs WHERE primary_batch=1')}
            self.assertTrue(set(keys)<=all_refs)
        # Save a whole workspace under one stable snapshot and restore to a new location.
        temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup)
        out=Path(temp.name)/'backup';restored=Path(temp.name)/'restored'
        self.assertEqual(entry.workspace_backup(self.root,out)['databases'],len(self.plan['lanes'])+2)
        entry.workspace_restore(out,restored)
        self.assertTrue(entry.verify(restored)['ok'])
        with engine.state(restored) as db:
            self.assertEqual(engine.current(db,task)['owner'],'author')

if __name__=='__main__':unittest.main()
