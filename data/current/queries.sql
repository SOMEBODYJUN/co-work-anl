-- HIT_third_rank_and_nonacceptance
SELECT f.fact_id,f.person_id,f.application_id,f.feature,f.value,f.phase,e.quote,e.source_id FROM facts f LEFT JOIN evidence e ON e.owner_type='fact' AND e.owner_id=f.fact_id WHERE f.application_id='M01-B-v0.1:A00063' ORDER BY f.fact_id;

-- SDU_XMU_exact_program_phase
SELECT application_id,person_id,school,department,program,degree,phase,detail_basis,source_docs FROM current_application_detail WHERE school IN ('山东大学','厦门大学') ORDER BY person_id,phase,school,program;

-- RUC_distinct_programs_same_person_phase
SELECT a.application_id,a.person_id,a.school,a.department,a.program,a.phase,json_extract(f.payload,'$.I') inherited_I,json_extract(f.payload,'$.history_evidence_ref') inherited_evidence_ref FROM current_application_detail a LEFT JOIN frozen_b9_events f ON a.application_id=f.event_id WHERE a.school='中国人民大学' AND a.person_id IN (SELECT person_id FROM current_application_detail WHERE school='中国人民大学' GROUP BY person_id,phase HAVING COUNT(*)>1) ORDER BY a.person_id,a.phase,a.application_id;

-- A3_cross_source_enrichment_existing_person
SELECT f.fact_id,f.person_id,f.application_id,f.doc_id,f.feature,f.value,f.phase,e.quote FROM facts f LEFT JOIN evidence e ON e.owner_type='fact' AND e.owner_id=f.fact_id WHERE f.person_id='M01-B-v0.1:P00084' AND f.doc_id IN ('ZH-52B17682D8','ZH-2C413BFE30','ZH-E74C77DB19') ORDER BY f.doc_id,f.fact_id;

-- short_zero_access_no_invented_schools
SELECT count_id,person_id,doc_id,feature,value,phase,scope,can_expand_unnamed_applications FROM counts WHERE value='0' AND (feature LIKE '%access%' OR feature LIKE '%invit%' OR feature LIKE '%screen%');

-- source_quality_old_and_new
SELECT application_id,person_id,school,department,program,phase,source_docs,frozen_event_ids,source_quality,strict_view_eligible,in_frozen_302 FROM current_application_detail WHERE strict_view_eligible=0 ORDER BY person_id,application_id;

-- 6EE_distinct_author_commenter
SELECT alias_id,person_id,resolution FROM person_aliases WHERE alias_id IN ('ZH-6EE06AADEA:P001','ZH-6EE06AADEA:U001','B|P-037-1','B|P-037-2') ORDER BY alias_id;