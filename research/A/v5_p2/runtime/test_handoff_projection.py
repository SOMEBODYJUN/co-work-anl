#!/usr/bin/env python3
"""Regression checks for V5 handoff. Standard library only.

Run from an extracted package:
    python runtime/test_handoff_projection.py --frozen
For later batches omit --frozen to check generic invariants. A successful
projection test is NOT a successful independent semantic reading experiment.
"""
import argparse, collections, json, hashlib
from pathlib import Path
import runner, v4_view
from application_projection import project_packet, CORE, FIELDS, map_event, distinct, scalar_or_list

ROOT=Path(__file__).resolve().parents[1]
def require(x,msg):
    if not x:raise AssertionError(msg)

def run(db,frozen=False):
    c=runner.dbopen(db)
    pks=runner.latest(c)
    d=v4_view.snapshot(c)
    a={r["application_id"]:r for r in d["applications"]}
    rel={(r["application_id"],r["actor"]):r for r in d["application_related_subjects"]}
    es={e["id"]:e for p in pks for e in p["entities"]}
    records={r["id"]:r for p in pks for r in p["records"]}
    events={i:r for i,r in records.items() if r["kind"]=="event" and es.get(r.get("object"),{}).get("kind")=="AP"}
    tests=[]
    def test(name,fn):
        fn();tests.append({"test":name,"status":"pass"})
    def structural():
        require(c.execute("pragma integrity_check").fetchone()[0]=="ok","SQLite integrity")
        for p in pks:runner.verify(c,p)
        for r in c.execute("select source_id,title,text,sha from source"):
            require(r["sha"]==runner.sha(runner.jd([r["title"],r["text"]])),"source hash "+r["source_id"])
        require(len(d["semantic_records"])==len(records),"semantic count")
    test("all_current_packets_and_raw_source_hashes",structural)

    def event_coverage():
        ledger=d["application_event_ledger"]
        ids=[x["record_id"] for x in ledger]
        require(len(ids)==len(set(ids)) and set(ids)==set(events),"AP event coverage or duplicate")
        for x in ledger:
            r=events[x["record_id"]]
            require(x["actor"]==r["actor"] and x["application_id"]==r["object"],"ledger actor/object mismatch")
            require(x["raw_semantic_value"]==r["value"] and x["feature"]==r["feature"] and x["phase"]==r.get("phase") and x["evidence"]==r["evidence"],"ledger lost raw value/phase/evidence")
            require((x["mapped_fields"],x["mapping_status"])==map_event(r),"mapping mismatch")
            owner=a[x["application_id"]]["actor"]
            row=a[x["application_id"]] if x["actor"]==owner else rel[(x["application_id"],x["actor"])]
            require(x["record_id"] in row["event_record_ids"],"event missing from actor row")
            require(x["record_id"] in [e["record_id"] for e in row["event_fields_raw"][r["feature"]]],"missing raw field")
            for f,v in x["mapped_fields"].items():
                require(any(x["record_id"] in t["record_ids"] and v==t["value"] for t in row["state_trace"][f]),"mapped event missing from state trace")
            if x["mapping_status"].startswith("review_"):
                require(any(y["record_id"]==x["record_id"] for y in d["application_projection_review"]),"unmapped event not flagged")
        require(sum(x["event_count"] for x in d["applications"]+d["application_related_subjects"])==len(events),"event partition")
    test("all_AP_events_retained_and_partitioned_by_actor",event_coverage)

    def trace_coverage():
        require(len(a)==sum(e["kind"]=="AP" for e in es.values()),"one candidate row per AP")
        for row in d["applications"]+d["application_related_subjects"]:
            require(row["event_count"]==len(row["event_record_ids"]),"row event count")
            for f in FIELDS:
                traces=row["state_trace"].get(f,[])
                ids=list(dict.fromkeys(i for t in traces for i in t["record_ids"]))
                require(row[f+"_record_ids"]==ids,"state ID drift")
                require(row[f]==scalar_or_list([t["value"] for t in traces]),"state value drift")
                for i in ids:
                    r=records[i]
                    require(r["actor"]==row["actor"] and r["object"]==row["application_id"],"cross-actor state leak: "+i)
            require([x["record_id"] for x in row["assessment_components_raw"]]==row["assessment_component_record_ids"],"assessment detail coverage")
            for x in row["assessment_components_raw"]:
                require(x["value"]==records[x["record_id"]]["value"],"assessment component detail lost")
            for i in row["assessment_component_record_ids"]:
                require(records[i]["actor"]==row["actor"] and records[i]["object"]==row["application_id"],"assessment actor mismatch")
        for row in d["applications"]:
            direct=[r for r in events.values() if r["actor"]==row["actor"] and r["object"]==row["application_id"] and r["feature"] in CORE]
            for r in direct:
                require(r["id"] in row[r["feature"]+"_record_ids"],"old direct state lost: "+r["id"])
    test("state_trace_referential_integrity_and_legacy_fields",trace_coverage)

    def synthetic():
        # Explicitly multiple people claiming submissions for one object: do not guess.
        p={"thread_id":"SYN","entities":[{"id":"P1","kind":"P","role":"applicant"},{"id":"P2","kind":"P","role":"applicant"},{"id":"AP","kind":"AP","name":"test","attrs":{}}],
           "records":[{"id":"R1","kind":"event","actor":"P1","object":"AP","feature":"submission","value":"listed_as_submitted","evidence":[]},
                      {"id":"R2","kind":"event","actor":"P2","object":"AP","feature":"submission","value":"listed_as_submitted","evidence":[]},
                      {"id":"R3","kind":"event","actor":"P1","object":"AP","feature":"offer","value":"new_unrecognized_state","evidence":[]},
                      {"id":"R4","kind":"event","actor":"P2","object":"AP","feature":"future_new_field","value":{"x":1},"evidence":[]}]}
        out=project_packet(p)
        row=out["applications"][0]
        require(row["actor"] is None and row["owner_status"]=="ambiguous_submission_actors" and row["event_count"]==0,"ambiguous owner guessed")
        require(len(out["application_related_subjects"])==2 and len(out["application_event_ledger"])==4,"ambiguous events lost")
        r1=next(r for r in out["application_related_subjects"] if r["actor"]=="P1")
        require(r1["offer"]=="new_unrecognized_state" and r1["offer_status"] is None,"unknown offer fabricated or lost")
        issues={r["issue"] for r in out["application_projection_review"]}
        require(issues=={"ambiguous_submission_actors","review_unmapped_value","review_unmapped_feature"},"future field/value not flagged")
        # Unknown fields must survive as raw records, even when a unique owner is known.
        p["records"]=[p["records"][0],p["records"][2],{**p["records"][3],"actor":"P1"}]
        out=project_packet(p)
        require("future_new_field" in out["applications"][0]["event_fields_raw"],"future field lost")
        require(len(out["application_projection_review"])==2,"unknown event warning missing")
    test("synthetic_ambiguous_owner_and_new_field_fail_safe",synthetic)

    def source_fields():
        for row in d["applications"]:
            if row.get("direction") is not None and row.get("direction_record_ids"):
                for rid in row["direction_record_ids"]:
                    r=records[rid]
                    require(r["actor"]==row["actor"] and r["object"]==row["application_id"],"direction actor/object mismatch")
                    require(r["value"]["label"]==row["direction"] and r["value"]["group"]==row["direction_group"],"direction normalization drift")
                    require(r["value"]["scope"]==row["direction_scope"],"direction scope drift")
            for f in ("applied_degree","achieved_degree","degree_level_estimate","effect"):
                for rid in row.get(f+"_record_ids",[]):
                    r=records[rid]
                    require(r["actor"]==row["actor"] and r["object"]==row["application_id"],"field actor/object mismatch "+f)
                    require(r["value"]==row[f],"field value drift "+f)
            if row.get("portfolio_direction_record_ids"):
                for rid in row["portfolio_direction_record_ids"]:
                    r=records[rid]
                    require(r["actor"]==row["actor"] and r["object"] is None and r["value"]==row["portfolio_direction"],"portfolio context leak")
            if row.get("selection_effect")!="yes":
                require(row.get("selection_assessment_available") is None,"nonselection promoted to valid selection access")
            if row.get("selection_assessment_available")=="yes":
                require(row["assessment_available"]=="yes" and row["selection_effect"]=="yes","valid access without evidence")
    test("source_field_provenance_and_selection_scope",source_fields)

    if frozen:
        def baseline():
            m=json.loads((ROOT/"research"/"current_counts_p2.json").read_text(encoding="utf8"))
            require({k:len(v) for k,v in d.items()}==m["counts"],"current derived counts drift")
            require(len(pks)==26 and len(a)==216 and len(rel)==2,"candidate population changed")
            require(c.execute("select count(*) from history").fetchone()[0]==21503,"history changed")
            require(dict(c.execute("select status,count(*) from queue group by status").fetchall())=={"committed":26,"pending":2208},"queue changed")
            prior=json.loads((ROOT/"quality"/"source_revision_manifest.json").read_text(encoding="utf8"))
            for x in prior:
                q=c.execute("select hash,payload from packet where thread_id=? and revision=?",(x["thread_id"],x["p1_revision"])).fetchone()
                require(q is not None and q["hash"]==x["p1_hash"] and runner.sha(runner.jd(json.loads(q["payload"])))==q["hash"],"p1 version lost")
                require(c.execute("select revision from latest_packet where thread_id=?",(x["thread_id"],)).fetchone()[0]==x["p2_revision"],"current revision mismatch")
            for p in pks:
                require(json.loads((ROOT/"packets"/(p["thread_id"]+".json")).read_text(encoding="utf8"))==p,"file/db mismatch")
        test("frozen_p2_and_all_p1_revisions_preserved",baseline)

        def b840():
            b="ZH-B8404EDAE7:"
            for i in range(1,15):
                row=a[b+f"AP{i:03d}"]
                require(row["submission"]=="listed_as_submitted" and row["effect"]=="selection","B840 submission/effect not repaired")
                require(row["applied_degree"] is not None,"B840 application degree missing")
                positive=i in (2,3,4,5,6,7,9,11,14)
                formal=i in (3,4,5,6,7,9,11,14)
                require(row["assessment_available"]==("yes" if positive else "no"),"B840 actual access state")
                require(row["formal_interview_available"]==("yes" if formal else "no"),"B840 formal interview state")
                require(row["selection_assessment_available"]==row["assessment_available"],"B840 effective access")
                require(row["submission_record_ids"] and row["effect_record_ids"] and row["assessment_available_record_ids"],"B840 missing provenance")
            expected={
                "AP001":{"initial_screen":"failed","actor":b+"P001","application_unit":"grouped_application_items_count_unknown"},
                "AP002":{"attendance":"partial","interview_attendance":"none","assessment_result":"failed","offer_status":None},
                "AP003":{"attendance":"any","excellent_status":"yes","offer_status":"reported_yes","mentor_match_status":"matched","applied_degree":"professional_master","matched_degree":"academic_master"},
                "AP004":{"attendance":"any","excellent_status":"yes","offer_status":"uncertain"},
                "AP005":{"attendance":"any","assessment_result":"failed_after_interview","offer_status":"no"},
                "AP006":{"attendance":"none","applied_degree":"academic_master","withdrawal_status":"voluntary"},
                "AP007":{"attendance":"none","choice":"declined_after_prior_offer"},
                "AP009":{"attendance":"any","excellent_status":"yes","offer_status":"reported_yes","mentor_match_status":"matched"},
                "AP011":{"attendance":"none"},
                "AP012":{"direction":None,"portfolio_direction":"计算机相关"},
                "AP014":{"initial_screen":"passed","attendance":"none","offer_status":None,"choice":"declined"}
            }
            for aid,states in expected.items():
                for f,v in states.items():require(a[b+aid][f]==v,f"{aid}:{f} expected {v!r}, got {a[b+aid][f]!r}")
            require(a[b+"AP001"]["initial_screen_record_ids"]==[b+"R0008"],"peer mixed into author")
            require(rel[(b+"AP001",b+"P003")]["initial_screen"]=="通过，未联系老师","peer state lost")
            require(rel[(b+"AP003",b+"P002")]["event_fields_raw"]["excellent_batch"][0]["value"]=="第二批优营","peer award batch lost")
            require(a[b+"AP003"]["event_fields_raw"]["excellent_batch"][0]["value"]=="第一批优营","award batch mixed")
            require(a[b+"AP003"]["event_fields_raw"]["access_batch"][0]["value"].endswith("第二批候补入"),"access batch lost")
            require(not any(x["independent_application"] for x in rel.values()),"related actor counted as independent AP")
            require(a[b+"AP003"]["acceptance_reported"] is None and a[b+"AP009"]["acceptance_reported"] is None,"offer promoted to acceptance")
            require([x["value"]["evaluation"] for x in a[b+"AP005"]["assessment_components_raw"]]==["通过","被拒"],"software institute round results lost")
        test("B840_all_14_source_rows_and_two_person_separation",b840)

        def negative():
            for aid,states in {
                "ZH-79D99E2864:AP004":{"attendance":"none","initial_screen":"passed","outcome_signal":"lab_pass_only","offer_status":None},
                "ZH-A699D44E86:AP010":{"attendance":"briefing_attended","offer_status":None,"selection_assessment_available":None},
                "ZH-1339832528:AP036":{"assessment_available":"no_followup_reported","attendance":"none","offer_status":None,"selection_assessment_available":"no"},
                "ZH-6EE06AADEA:AP007":{"attendance":"any","offer_status":"no"},
                "ZH-2515DC369B:AP010":{"outcome_signal":"group_first_prize","offer_status":None,"selection_assessment_available":None},
                "ZH-F000228C4B:AP017":{"assessment_available":None,"effect":"unknown"},
                "ZH-A699D44E86:AP017":{"submission":"not_submitted","selection_assessment_available":None}
            }.items():
                for f,v in states.items():require(a[aid][f]==v,"negative control "+aid+":"+f)
            require(a["ZH-1339832528:AP001"]["direction"] is None and a["ZH-1339832528:AP001"]["portfolio_direction"]=="计算机/机器学习","portfolio treated as actual program")
            require(a["ZH-1339832528:AP024"]["assessment_available"] is None,"absence from list treated as confirmed refusal")
        test("known_negative_controls_no_false_offers_or_degree_imputation",negative)

        def historical():
            for key in ("R02P00038","R02P00040","B|APP-037-0065"):
                z=v4_view.subject_view(c,key)
                require(z["records"] and z["applications"],"historical view lost "+key)
            z=v4_view.subject_view(c,"R02P00040")
            require(len(z["source_entities"])==2 and len(z["applications"])==5,"fused subject changed")
            require({x["thread_id"] for x in z["source_entities"]}=={"ZH-79D99E2864","ZH-7D06E30BB2"},"source linkage drift")
        test("historical_subject_queries_preserved",historical)

        def carry_forward():
            m=[r for r in d["measurements"] if r["thread_id"]=="ZH-2B67AA1787" and r["variable"]=="award.competition.reported_count"]
            require(sorted((r["phase_raw"],r["value"]) for r in m)==[("pre",0),("summer",0)],"competition carry-forward not repaired")
            pre=next(r for r in m if r["phase_raw"]=="pre")
            r=records[pre["record_id"]]
            require(r["kind"]=="inference" and r["mode"]=="derived_or_conditional" and r["derived_from"]==["ZH-2B67AA1787:R0006"],"carry-forward provenance")
            require(any("其他照旧" in e["quote"] for e in r["evidence"]),"carry-forward anchor absent")
            require({x["value"] for x in d["measurements"] if x["thread_id"]=="ZH-2B67AA1787" and x["variable"]=="academic.rank_pct"}=={9,5},"rank stage overwritten")
        test("2B67_stage_background_source_repair",carry_forward)

        def mechanism():
            cards=runner.readjl(ROOT/"research"/"mechanism_cards.jsonl")
            mc=next(x for x in cards if x["id"]=="MC04")
            require(mc["revision"]==3 and len(mc["members"])==14,"MC04 feedback missing")
            require(records[mc["anchor_record"]]["value"]["claim"]==mc["claim"],"card/database mismatch")
            hits=runner.search_knowledge(c,[["竞争者"],["退出"],["名单"]],limit=15)
            require(any(h["id"]==mc["anchor_record"] and h["layer"]=="current" for h in hits),"updated mechanism not retrievable")
            import csv
            with (ROOT/"analysis"/"competition_pool_observations.csv").open(encoding="utf-8-sig",newline="") as f:rows=list(csv.DictReader(f))
            mids={m["measurement_id"]:m for m in d["measurements"]}
            require(len(rows)==15 and len({r["measurement_id"] for r in rows})==15,"duplicate pool measurements")
            for r in rows:
                m=mids[r["measurement_id"]]
                require(m["record_id"]==r["record_id"] and m["variable"]==r["source_variable"],"pool source measurement drift")
            x=[r for r in rows if r["application_id"]=="ZH-2B67AA1787:AP010"]
            require({(r["variable"],r["unit"],r["value"]) for r in x}=={("group.camp.planned_count","person","100"),("group.chat.member_count","account","240")},"camp plan/chat denominator confused")
        test("competition_mechanism_and_group_units",mechanism)
    m=[r for r in d["measurements"] if r["thread_id"]=="ZH-2B67AA1787" and r["variable"]=="award.competition.reported_count"]
    reading_regression={"case":"READ-REG-001","summer":[r["value"] for r in m if r["phase_raw"]=="summer"],"pre":[r["value"] for r in m if r["phase_raw"]=="pre"]}
    reading_regression["status"]="source_repaired_not_independent_test" if reading_regression["summer"]==[0] and reading_regression["pre"]==[0] else "requires_semantic_review"
    report={"projection_tests":tests,"pass_count":len(tests),"reading_regression":reading_regression,
            "application_count":len(a),"AP_event_count":len(events),"related_context_count":len(rel),
            "mapping_status_counts":dict(collections.Counter(x["mapping_status"] for x in d["application_event_ledger"])),
            "note":"Current source-repair and projection checks; no independent-agent migration test."}
    c.close();return report
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--db",default=str(ROOT/"state"/"knowledge.sqlite"));p.add_argument("--frozen",action="store_true")
    args=p.parse_args()
    if not Path(args.db).is_file():p.error("database not found")
    print(json.dumps(run(args.db,args.frozen),ensure_ascii=False,indent=2))
