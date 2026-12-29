"""Storage/dispatch regressions, not evidence of a model's research quality."""
import json
import sqlite3
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import knowledge as k
import test_data_regressions as fixtures


class FormalContractTests(unittest.TestCase):
    def setUp(self):
        self.fx=fixtures.StorageRegressionTests('test_exact_pilot_and_preserved_sample_queue')
        self.fx.setUp()

    def tearDown(self):
        self.fx.tearDown()

    def record(self,rid='event'):
        return {'id':rid,'kind':'synthetic process','text':'A source-backed fixture',
                'source_blocks':['T-0#text:0001']}

    def audit(self,disposition='keep_semantic',ids=None,**targets):
        return {'semantic_ids':ids or ['event'],'disposition':disposition,
                'rationale':'Synthetic regression only',
                'evidence':['[src:T-0#text:0001]'],**targets}

    def rejected(self,decision,pattern):
        run=self.fx.prepared()
        self.fx.assert_rejected(run,decision,pattern)

    def test_missing_audit_is_rejected_even_for_small_or_flagless_round(self):
        self.fx.pilot()
        run=self.fx.prepared()
        inp=k.load(run/'input.json');inp.pop('promotion_audit_required',None)
        k.save(run/'input.json',inp)
        self.fx.write(run,{})
        k.save(run/'decision.json',{})
        before=self.fx.counts()
        with self.assertRaisesRegex(ValueError,'needs promotion_audit'):
            k.commit(self.fx.c,run)
        self.assertEqual(before,self.fx.counts())

    def test_audit_cannot_omit_or_invent_new_semantic_ids(self):
        self.fx.pilot()
        for audit in ([],[self.audit(ids=['ghost'])]):
            self.rejected({'semantic_records':[self.record()],
                           'promotion_audit':audit},'cover every new semantic')

    def test_duplicate_dispositions_in_one_or_two_rows_are_rejected(self):
        self.fx.pilot()
        for audit in ([self.audit(ids=['event','event'])],
                      [self.audit(),self.audit()]):
            self.rejected({'semantic_records':[self.record()],
                           'promotion_audit':audit},'one promotion disposition')

    def test_observation_label_cannot_substitute_for_actual_output(self):
        self.fx.pilot()
        self.rejected({'semantic_records':[self.record()],
                       'promotion_audit':[self.audit('observation',observation_refs=['@missing'])]},
                      'actual observations')

    def test_blank_observation_and_invalid_audit_evidence_are_rejected(self):
        self.fx.pilot()
        self.rejected({'observations':[{'text':'   '}],'promotion_audit':[]},'nonempty text')
        for evidence in ([{}],['  '],['[src:MISSING]']):
            item=self.audit();item['evidence']=evidence
            self.rejected({'semantic_records':[self.record()],'promotion_audit':[item]},
                          'nonempty strings|Unknown audit source')

    def test_new_semantic_cannot_lose_its_provenance(self):
        self.fx.pilot()
        item=self.record();item.pop('source_blocks');item['text']='CAT-000001 is only prose'
        self.rejected({'semantic_records':[item],'promotion_audit':[self.audit()]},
                      'source/report/claim anchor')

    def test_external_question_can_remain_uncategorized_with_explicit_url(self):
        self.fx.pilot()
        item=self.record();item.pop('source_blocks')
        item.update(evidence_urls=['https://example.org/question'],uncategorized_reason='New topic remains open')
        run=self.fx.prepared()
        self.fx.write(run,{'semantic_records':[item],'promotion_audit':[self.audit()]})
        receipt=k.commit(self.fx.c,run)
        stored=k.semantic_detail(self.fx.c,'event',receipt['seq'])
        self.assertEqual(stored['data']['evidence_urls'],['https://example.org/question'])

    def test_explicit_empty_summary_or_report_is_rejected_on_revision(self):
        rid,cid=self.fx.first_knowledge()
        self.rejected({'claims':[{'ref':cid,'summary':'   '}],'promotion_audit':[]},
                      'non-empty summary')
        self.rejected({'reports':[{'ref':rid,'body':'   '}],'promotion_audit':[]},
                      'body must be nonempty')

    def test_observation_indices_reject_boolean_negative_and_out_of_range(self):
        self.fx.pilot()
        obs=[{'text':'Actual fixture [src:T-0#text:0001]'}]
        for positions in ([True],[-1],[1],[]):
            self.rejected({'semantic_records':[self.record()],'observations':obs,
                           'promotion_audit':[self.audit('observation',observation_indices=positions)]},
                          'zero-based integer')

    def test_observation_locator_is_unambiguous_and_aliases_unique(self):
        self.fx.pilot()
        self.rejected({'semantic_records':[self.record()],
                       'observations':[{'ref':'@obs','text':'Fixture'}],
                       'promotion_audit':[self.audit('observation',observation_refs=['@obs'],observation_indices=[0])]},
                      'exactly one')
        self.rejected({'observations':[{'ref':'@obs','text':'One'},{'ref':'@obs','text':'Two'}],
                       'promotion_audit':[]},'Repeated observation ref')

    def test_multiple_records_can_support_one_real_observation_and_read_back(self):
        self.fx.pilot()
        run=self.fx.prepared()
        self.fx.write(run,{'semantic_records':[self.record('one'),self.record('two')],
                          'observations':[{'ref':'@obs','text':'Fixture [src:T-0#text:0001]'}],
                          'promotion_audit':[self.audit('observation',ids=['one','two'],observation_refs=['@obs'])]})
        receipt=k.commit(self.fx.c,run)
        oid=receipt['observation_refs']['@obs']
        self.assertEqual(receipt['observation_ids'],[oid])
        self.assertIn('Fixture',k.observation_detail(self.fx.c,oid)['text'])
        self.assertEqual(receipt,k.commit(self.fx.c,run))

    def test_new_claim_requires_matching_new_claim_change(self):
        self.fx.pilot()
        self.rejected({'semantic_records':[self.record()],
                       'promotion_audit':[self.audit('new_claim',claim_refs=['@missing'])]},
                      "this round's claims")
        run=self.fx.prepared()
        self.fx.write(run,{'semantic_records':[self.record()],
                          'reports':[{'ref':'@paper','body':'Fixture [src:T-0#text:0001]'}],
                          'claims':[{'ref':'@claim','summary':'Fixture condition','report':'@paper'}],
                          'promotion_audit':[self.audit('new_claim',claim_refs=['@claim'])]})
        receipt=k.commit(self.fx.c,run)
        self.assertEqual(k.claim_detail(self.fx.c,receipt['aliases']['@claim'])['version'],1)

    def test_revision_requires_actual_revision_not_just_old_claim_reference(self):
        _,cid=self.fx.first_knowledge()
        self.rejected({'semantic_records':[self.record()],
                       'promotion_audit':[self.audit('revise_claim',claim_refs=[cid])]},
                      "this round's claims")
        run=self.fx.prepared()
        self.fx.write(run,{'semantic_records':[self.record()],
                          'claims':[{'ref':cid,'summary':'Revised fixture'}],
                          'promotion_audit':[self.audit('revise_claim',claim_refs=[cid])]})
        k.commit(self.fx.c,run)
        self.assertEqual(k.claim_detail(self.fx.c,cid)['version'],2)

    def test_duplicate_requires_real_existing_record(self):
        self.fx.pilot([self.record('prior')])
        self.rejected({'semantic_records':[self.record()],
                       'promotion_audit':[self.audit('duplicate',duplicate_of=['0:missing'])]},
                      'Unknown duplicate')
        self.rejected({'semantic_records':[self.record()],
                       'promotion_audit':[self.audit('duplicate',duplicate_of=['9'*100+':prior'])]},
                      'Unknown duplicate')
        run=self.fx.prepared()
        self.fx.write(run,{'semantic_records':[self.record()],
                          'promotion_audit':[self.audit('duplicate',duplicate_of=['0:prior'])]})
        k.commit(self.fx.c,run)

    def test_no_semantic_records_does_not_prevent_independent_observations(self):
        self.fx.pilot()
        run=self.fx.prepared()
        self.fx.write(run,{'observations':[{'text':'Additional evidence [src:T-0#text:0001]'}],
                          'promotion_audit':[]})
        receipt=k.commit(self.fx.c,run)
        self.assertEqual(len(receipt['observation_ids']),1)
        self.assertEqual(receipt['semantic_records'],[])

    def test_committed_legacy_artifact_is_idempotent_under_its_old_contract(self):
        self.fx.pilot()
        run=self.fx.prepared()
        self.fx.write(run,{})
        k.save(run/'decision.json',{'handoff':'Historical fixture without audit'})
        with mock.patch.object(k,'validate_formal_dispositions',return_value=None):
            receipt=k.commit(self.fx.c,run)
        before=self.fx.counts()
        self.assertEqual(receipt,k.commit(self.fx.c,run))
        self.assertEqual(before,self.fx.counts())

    def test_new_article_cannot_bypass_pending_revisit(self):
        self.fx.first_knowledge()
        next_id=k.next_article(self.fx.c)['id']
        self.fx.c.execute("INSERT INTO meta VALUES('reading_plan',?)",
                          (json.dumps({'first':1,'last':1,'after':1}),))
        self.fx.c.commit()
        run=self.fx.prepared()
        inp=k.load(run/'input.json');inp.update(kind='article',thread=next_id)
        k.save(run/'input.json',inp)
        self.fx.write(run,{'promotion_audit':[]})
        before=self.fx.counts()
        with self.assertRaisesRegex(ValueError,'active revisit queue'):
            k.commit(self.fx.c,run)
        self.assertEqual(before,self.fx.counts())

    def test_coverage_counts_union_of_real_pilot_and_formal_source_ids(self):
        self.fx.first_knowledge()
        row=k.one(self.fx.c,'SELECT input FROM rounds WHERE seq=0')
        inp=json.loads(row['input']);inp['threads'].append({'id':'T-1'})
        self.fx.c.execute('UPDATE rounds SET input=? WHERE seq=0',(json.dumps(inp),))
        self.fx.c.commit()
        coverage=k.article_coverage(self.fx.c)
        self.assertEqual((coverage['total_articles'],coverage['pilot_articles'],coverage['formal_articles']),
                         (4,2,1))
        self.assertEqual((coverage['covered_articles'],coverage['remaining_articles']),(2,2))

    def test_queue_does_not_depend_on_sqlite_placeholder_limit(self):
        self.fx.first_knowledge()
        if not hasattr(self.fx.c,"setlimit"):
            self.skipTest("SQLite runtime limit API is unavailable on Python 3.10")
        self.fx.c.setlimit(sqlite3.SQLITE_LIMIT_VARIABLE_NUMBER,1)
        self.assertEqual(k.next_article(self.fx.c),{'id':'T-2'})

    def test_all_corpus_done_requires_both_new_and_revisit_queues_empty(self):
        self.fx.pilot()
        for _ in range(3):
            run=self.fx.prepared();self.fx.write(run,{'promotion_audit':[]})
            k.commit(self.fx.c,run)
        self.assertTrue(k.status(self.fx.c)['coverage']['done'])
        self.fx.c.execute("INSERT INTO meta VALUES('reading_plan',?)",
                          (json.dumps({'first':1,'last':1,'after':3}),))
        self.fx.c.commit()
        coverage=k.status(self.fx.c)['coverage']
        self.assertEqual((coverage['remaining_articles'],coverage['remaining_revisits']),(0,1))
        self.assertFalse(coverage['done'])
        run=self.fx.prepared();self.fx.write(run,{'promotion_audit':[]})
        k.commit(self.fx.c,run)
        self.assertTrue(k.status(self.fx.c)['coverage']['done'])


if __name__=='__main__':
    unittest.main(verbosity=2)
