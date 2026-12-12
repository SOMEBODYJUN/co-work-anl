"""V5 handoff patch: actor-scoped application projection with an auditable event ledger.

Only explicit, enumerated semantic mappings are made. Raw values, phase, provenance
and other actors' records survive. An application row is still a candidate object,
not evidence of submission, an independent person, or a formal admission.
"""
import json
from collections import defaultdict

VERSION = "V5-handoff-p2"
CORE = ("submission","initial_screen","assessment_available","attendance","outcome_signal","choice")
ALIASES = ("assessment","interview","excellent","offer","withdrawal","mentor_match")
DERIVED = ("assessment_result","interview_attendance","excellent_status","offer_status",
           "withdrawal_status","mentor_match_status","matched_degree",
           "provisional_admission_status","acceptance_reported","waitlist_status","formal_interview_available")
FIELDS = CORE + ALIASES + DERIVED
# Known contextual features are retained verbatim; they are not lost simply
# because no canonical column exists. New features are visible in the review log.
CONTEXT = set("""access_batch access_transition admissions_feedback alternative_choice
assessment_date assessment_fit assessment_result_scope assessment_weight chosen_direction
decision_error decision_trigger degree_choice degree_option excellent_batch excellent_rank
final_destination final_mentor_return lab_interview lab_pass late_contact matching_participation
mentor_capacity mentor_capacity_feedback mentor_commitment mentor_confirmation mentor_contact
mentor_feedback mentor_fit mentor_recommendation mentor_search mentor_search_delay opportunity_uncertainty
option_state outcome_signal_detail outcome_transition paper_screen_notice perceived_security
performance performance_context preference preparation_mismatch prior_option prior_option_state
private_assessment_result private_assessment_round1 private_round private_round2 private_selection_chain
program_degree_slots recruitment_rule_change screen_date screen_transition strategy system_filled time_cost""".split())
CORE_VALUES = {
    "submission": {"listed_as_submitted","entailed_from_activity","unknown","not_submitted"},
    "initial_screen": {"passed","rejected","listed_passed","not_listed","listed_access_uncertain",
                       "passed_later","listed_access","failed","通过，未联系老师"},
    "assessment_available": {"yes","cancelled","no_followup_reported","mentor_recommended",
                             "mentor_possible_recommendation","practice_or_selection_unclear",
                             "no","no_initial_access","not_applicable_briefing","practice_only","activity_assessment_effect_unknown"},
    "attendance": {"any","none","partial","briefing_attended","private_interview_only",
                   "conflicting_summary","briefing_and_machine","unknown"},
    "choice": {"declined_degree_location","declined","final_selected","declined_admission",
               "declined_conflict","declined_after_prior_offer","direction_mismatch","declined_waitlist",
               "not_filled","另团沈阳考核撞东南放弃","system_filled","withdraw_after_interview",
               "declined_mentor_matching","declined_preferred_location","withdraw_after_written",
               "not_selected","declined_before_submission","declined_no_suitable_mentor","declined_direction_mismatch"},
    "outcome_signal": {"excellent","offer_reported","provisional_admission","no_excellent",
                       "no_offer_reported","mentor_verbal_offer","waitlist","waitlist_converted",
                       "waitlist_call","excellent_high","admission_declined","first_prize_certificate",
                       "no_lab_offer","group_first_prize","waitlist_high","offer_reported_summary",
                       "offer_effect_uncertain","waitlist_call_and_conversion_reported",
                       "final_destination","first_assessment_failed","positive_feedback","medium_score",
                       "none_reported","private_assessment_failed","lab_pass_only","score_and_rank_only",
                       "briefing_excellent","mentor_reserved_slot","excellent_middle","waitlist_reported"}
}
# These are the actual semantic values present in V5, not a fuzzy text classifier.
ALIAS_MAP = {
    "assessment": {
        "attended": {"attendance":"any"},
        "not_attended": {"attendance":"none"},
        "failed": {"assessment_result":"failed"},
        "failed_after_interview": {"attendance":"any","assessment_result":"failed_after_interview",
                                   "interview_attendance":"any"},
        "学院青岛异地面": {}, # format/context only; not a claim about passage
    },
    "interview": {"not_attended":{"interview_attendance":"none"},
                  "attended":{"interview_attendance":"any"}},
    "excellent": {"yes":{"excellent_status":"yes","outcome_signal":"excellent"},
                  "no":{"excellent_status":"no","outcome_signal":"no_excellent"}},
    "offer": {"reported_yes":{"offer_status":"reported_yes","outcome_signal":"offer_reported"},
              "no":{"offer_status":"no","outcome_signal":"no_offer_reported"},
              "uncertain":{"offer_status":"uncertain","outcome_signal":"offer_effect_uncertain"}},
    "withdrawal": {"voluntary":{"withdrawal_status":"voluntary","choice":"declined"},
                   "与上交夏营冲突；权衡考核难度及优营率":{"withdrawal_status":"voluntary","choice":"declined_conflict"},
                   "已有offer，担心未套磁难找好导师":{"withdrawal_status":"voluntary","choice":"declined_after_prior_offer"}},
    "mentor_match": {"双选获得学硕":{"mentor_match_status":"matched","matched_degree":"academic_master"},
                     "提前套磁+第一批优营，获offer":{"mentor_match_status":"matched"}}
}
OUTCOME_MAP = {
    "excellent":{"excellent_status":"yes"},
    "excellent_high":{"excellent_status":"yes"},
    "excellent_middle":{"excellent_status":"yes"},
    "no_excellent":{"excellent_status":"no"},
    "briefing_excellent":{"excellent_status":"briefing_only"},
    "offer_reported":{"offer_status":"reported_yes"},
    "offer_reported_summary":{"offer_status":"reported_yes"},
    "no_offer_reported":{"offer_status":"no"},
    "offer_effect_uncertain":{"offer_status":"uncertain"},
    "provisional_admission":{"provisional_admission_status":"reported_yes"},
    "waitlist":{"waitlist_status":"listed"},
    "waitlist_high":{"waitlist_status":"listed"},
    "waitlist_reported":{"waitlist_status":"listed"},
    "waitlist_call":{"waitlist_status":"call_reported"},
    "waitlist_converted":{"waitlist_status":"conversion_reported"},
    "waitlist_call_and_conversion_reported":{"waitlist_status":"conversion_reported"}
}
INTERVIEW_FORMATS={"interview","面试","线下面试","线上面试","多对一面试","群面",
                   "written+interview","presentation/interview","pressure_interview",
                   "written_and_interview","written/interview","group_interview","group/written/interview"}

def jd(v):
    return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(",",":"))
def distinct(xs):
    return [json.loads(x) for x in dict.fromkeys(jd(v) for v in xs)]
def unique(xs):
    return list(dict.fromkeys(xs))
def scalar_or_list(xs):
    vs=distinct(xs)
    return None if not vs else vs[0] if len(vs)==1 else vs

def map_event(r):
    f,v=r["feature"],r["value"]
    mapped={}
    if f in CORE:
        mapped[f]=v
        status="direct" if isinstance(v,str) and v in CORE_VALUES[f] else "review_unmapped_value"
        if f=="outcome_signal" and isinstance(v,str):
            mapped.update(OUTCOME_MAP.get(v,{}))
    elif f in ALIASES:
        mapped[f]=v  # keep the new field even if its value is not recognized
        if isinstance(v,str) and v in ALIAS_MAP[f]:
            mapped.update(ALIAS_MAP[f][v])
            status="mapped_alias" if ALIAS_MAP[f][v] else "context_preserved"
        else:
            status="review_unmapped_value"
    elif f=="formal_interview_available":
        mapped[f]=v
        status="direct" if v in ("yes","no") else "review_unmapped_value"
    elif f=="acceptance_reported":
        mapped[f]=v  # reported assent, never infer system acceptance
        status="direct"
    elif f in CONTEXT:
        status="context_preserved"
    else:
        status="review_unmapped_feature"
    return mapped,status

def state_row(events,components,effect=None):
    trace=defaultdict(list)
    def put(field,value,rs,rule):
        trace[field].append({"value":value,"record_ids":[r["id"] for r in rs],
                             "source_features":[r["feature"] for r in rs],
                             "phases":[r.get("phase") for r in rs],"rule":rule})
    raw=defaultdict(list)
    for r in events:
        raw[r["feature"]].append({"record_id":r["id"],"value":r["value"],"phase":r.get("phase"),
                                   "mode":r.get("mode"),"scope":r.get("scope")})
        maps,status=map_event(r)
        for f,v in maps.items():
            put(f,v,[r],"direct" if f==r["feature"] else "explicit_alias:"+r["feature"])
    # Actual components are distinct from whole application attendance.
    # Never overwrite an explicit application-level state (e.g. lab interview
    # took place but the later college assessment was not attended).
    actual=[r for r in components if isinstance(r["value"],dict) and r["value"].get("actual_participation") is True]
    skipped=[r for r in components if isinstance(r["value"],dict) and r["value"].get("actual_participation") is False]
    # A reported completed paper screen is an actual assessment, not a formal
    # interview. Do not use private/lab/briefing components to infer attendance.
    qualifying=[r for r in actual if r["value"].get("format") in INTERVIEW_FORMATS|{"论文筛","written","machine","机试","线上测试","线上机试","线上笔试","online_written","专业笔试","英文笔试"}]
    explicit_no_interview=[r for r in events if r["feature"]=="interview" and r["value"]=="not_attended"]
    if not trace["attendance"] and qualifying:
        v="partial" if skipped or explicit_no_interview else "any"
        put("attendance",v,qualifying+skipped+explicit_no_interview,"derived_from_actual_assessment_components")
    # Interview participation can be inferred from explicit actual interview
    # components; a missing interview is not a negative.
    # No private/lab interview is promoted to a college interview.
    for r in components:
        v=r["value"]
        if not isinstance(v,dict) or v.get("format") not in INTERVIEW_FORMATS:continue
        if v.get("actual_participation") is True:
            put("interview_attendance","any",[r],"actual_interview_component")
            if effect in ("selection","selection_reported") and not trace["formal_interview_available"]:
                put("formal_interview_available","yes",[r],"derived_from_actual_selection_interview_component")
        elif v.get("actual_participation") is False:put("interview_attendance","none",[r],"explicit_nonparticipation_component")
    result={}
    for f in FIELDS:
        z=trace[f]
        result[f]=scalar_or_list([x["value"] for x in z])
        result[f+"_record_ids"]=unique(i for x in z for i in x["record_ids"])
    result["event_fields_raw"]=dict(raw)
    result["state_trace"]={k:v for k,v in trace.items() if v}
    result["event_record_ids"]=[r["id"] for r in events]
    result["event_count"]=len(events)
    result["assessment_component_record_ids"]=[r["id"] for r in components]
    result["assessment_components_raw"]=[{"record_id":r["id"],"phase":r.get("phase"),"mode":r.get("mode"),"scope":r.get("scope"),"value":r["value"]} for r in components]
    result["actual_assessment_component_ids"]=[r["id"] for r in actual]
    result["not_attended_assessment_component_ids"]=[r["id"] for r in skipped]
    # Different values are a review signal, not a declaration of contradiction:
    # excellent followed by offer, or early rejection followed by access, can be real.
    result["multi_state_fields"]=[f for f in FIELDS if len(distinct([x["value"] for x in trace[f]]))>1]
    return result

def project_packet(p,revision=None):
    """Return one candidate row per AP, separate related actors, and every AP event."""
    th=p["thread_id"]
    es={e["id"]:e for e in p["entities"]}
    by=defaultdict(list)
    for r in p["records"]:
        if r.get("object") in es and es[r["object"]]["kind"]=="AP":
            by[r["object"]].append(r)
    apps=[];related=[];ledger=[];review=[]
    for ap,e in es.items():
        if e["kind"]!="AP":continue
        rs=by[ap];events=[r for r in rs if r["kind"]=="event"]
        submit=unique(r["actor"] for r in events if r["feature"]=="submission")
        actors=unique(r["actor"] for r in events)
        if len(submit)==1:
            owner=submit[0];owner_status="single_submission_actor"
        elif len(submit)>1:
            owner=None;owner_status="ambiguous_submission_actors"
        elif len(actors)==1:
            owner=actors[0];owner_status="single_event_actor_no_submission"
        else:
            owner=None;owner_status="unresolved_owner"
        # Do not promote a non-person actor to an applicant.
        if owner is not None and es[owner]["kind"] not in ("P","U"):
            owner=None;owner_status="nonperson_owner"
        owner_events=[r for r in events if r["actor"]==owner]
        owner_components=[r for r in rs if r["actor"]==owner and r["kind"]=="assessment"]
        others=unique(r["actor"] for r in rs if r["actor"]!=owner)
        base=dict(e["attrs"])
        base.update(thread_id=th,packet_revision=revision,application_id=ap,name=e["name"],
                    actor=owner,actor_role=es[owner]["role"] if owner else None,
                    owner_status=owner_status,projection_version=VERSION,
                    candidate_only=True,related_actor_ids=others,
                    total_object_event_count=len(events),
                    related_event_count=len(events)-len(owner_events))
        base.update(state_row(owner_events,owner_components,base.get("effect")))
        # These fields define scope, not a statistical denominator.
        # Direction is a reported program/department/mentor field, not
        # necessarily the applicant's precise research topic.
        for field in ("direction","direction_group","direction_scope","portfolio_direction",
                      "degree","degree_normalized","applied_degree","achieved_degree",
                      "degree_intent","degree_level_estimate"):
            base.setdefault(field,None)
        effect=base.get("effect")
        if effect in ("selection","selection_reported"):
            base["selection_effect"]="yes"
        elif effect in ("briefing","briefing_with_mentor_contact","briefing_with_practice"):
            base["selection_effect"]="not_confirmed_selection" if effect=="briefing_with_practice" else "no"
        elif effect=="private_contact":
            base["selection_effect"]="private_contact_only"
        elif effect=="separate_route":
            base["selection_effect"]="separate_route"
        else:
            base["selection_effect"]=None
        av=base.get("assessment_available")
        if base["selection_effect"]=="yes" and av in ("yes","no"):
            base["selection_assessment_available"]=av
        elif base["selection_effect"]=="yes" and av in ("no_initial_access","cancelled","no_followup_reported"):
            base["selection_assessment_available"]="no"
        else:
            base["selection_assessment_available"]=None
        base["selection_assessment_record_ids"]=base.get("assessment_available_record_ids",[])
        base["application_unit"]=base.get("application_unit","local_candidate_object")
        apps.append(base)
        if owner_status!="single_submission_actor":
            review.append(dict(thread_id=th,application_id=ap,actor=owner,
                               issue=owner_status,record_id=None,feature=None,value=submit or actors,
                               action="Do not infer an independent submitted application; inspect packet."))
        for actor in others:
            group=[r for r in rs if r["actor"]==actor]
            evs=[r for r in group if r["kind"]=="event"]
            comp=[r for r in group if r["kind"]=="assessment"]
            z=dict(thread_id=th,packet_revision=revision,application_id=ap,name=e["name"],
                   actor=actor,actor_role=es[actor]["role"],owner_actor=owner,
                   owner_status="related_actor_context" if owner else "unresolved_actor_context",
                   projection_version=VERSION,independent_application=False,
                   related_record_ids=[r["id"] for r in group])
            z.update(state_row(evs,comp));related.append(z)
        for r in events:
            mapped,status=map_event(r)
            z=dict(thread_id=th,packet_revision=revision,application_id=ap,name=e["name"],
                   actor=r["actor"],actor_role=es[r["actor"]]["role"],owner_actor=owner,
                   row_scope="owner" if r["actor"]==owner else "related_actor_context",
                   record_id=r["id"],phase=r.get("phase"),event_date=r.get("event_date"),
                   feature=r["feature"],raw_semantic_value=r["value"],mode=r.get("mode"),
                   scope=r.get("scope"),evidence=r["evidence"],
                   mapped_fields=mapped,mapping_status=status,projection_version=VERSION)
            ledger.append(z)
            if status.startswith("review_"):
                review.append(dict(thread_id=th,application_id=ap,actor=r["actor"],issue=status,
                                   record_id=r["id"],feature=r["feature"],value=r["value"],
                                   action="Raw event retained; inspect before using a new canonical mapping."))
    return dict(applications=apps,application_related_subjects=related,
                application_event_ledger=ledger,application_projection_review=review)

# Header-only CSVs are valid outputs (e.g. a run with no unmapped events).
EMPTY_TABLE_HEADERS = {
    "application_projection_review": ["thread_id","application_id","actor","issue","record_id","feature","value","action"],
    "application_related_subjects": ["thread_id","packet_revision","application_id","name","actor","actor_role","owner_actor","owner_status","projection_version","independent_application","related_record_ids"],
    "application_event_ledger": ["thread_id","packet_revision","application_id","name","actor","actor_role","owner_actor","row_scope","record_id","phase","event_date","feature","raw_semantic_value","mode","scope","evidence","mapped_fields","mapping_status","projection_version"]
}
