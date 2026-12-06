"""Headless SocialSciKit ICR, consensus votes, QualiKit export and project I/O."""
from dataclasses import asdict

from integrations.qualitative.common import receipt, result, upstream, write_json, write_rows


def export(documents, book, answers, root, run_id, coding_commit, exchange_dir, request_ids):
    folder, commit = upstream("socialscikit")
    from integrations.qualitative.social_offline import load_offline_client_module
    load_offline_client_module(folder / "socialscikit/core/llm_client.py")
    from socialscikit.core.icr import ICRCalculator
    from socialscikit.core.project_io import load_project, save_project
    from socialscikit.qualikit.coder import CodingResult
    from socialscikit.qualikit.consensus import ConsensusCoder
    from socialscikit.qualikit.exporter import Exporter
    from socialscikit.qualikit.theme_definer import Theme
    from integrations.qualitative.coding import ROLES, assignment_rows

    for role in ROLES:
        assignment_rows(documents,answers,role,book)
    themes = [Theme(c["id"],c["definition"]) for c in book["codebook"]]
    votes, rows, disagreements, merged = [], [], [], []
    coder_sets = {role:[] for role in ROLES}
    for i, doc in enumerate(documents):
        key = doc["document_id"]
        raw = {role:{a["code"]:a for a in answers[role][key]} for role in ROLES}
        codings = []
        for role in ROLES:
            chosen = set(raw[role]) - {"UNCODED"}
            coder_sets[role].append(chosen)
            codings.append(CodingResult(text_id=i,text=doc["text"],themes=sorted(chosen)))
        # The two-coder upstream default admits a single vote (ceil(2/2)=1).
        # Strict intersection preserves unresolved one-vote themes for review.
        both, _, counts = ConsensusCoder._majority_vote(codings,threshold=2)
        votes.append({"document_id":key,"text_id":i,"vote_counts":counts,"shared_codes":both})
        merged.append(CodingResult(text_id=i,text=doc["text"],themes=both))
        for label in sorted(set(raw[ROLES[0]]) | set(raw[ROLES[1]])):
            left,right = (raw[role].get(label) for role in ROLES)
            if left is None or right is None or left["review"] != right["review"] or left["quote"] != right["quote"]:
                disagreements.append({"document_id":key,"code":label,
                                      "code_disagreement":not (left and right),
                                      "flag_disagreement":bool(left and right and left["review"] != right["review"]),
                                      "excerpt_disagreement":bool(left and right and left["quote"] != right["quote"]),
                                      ROLES[0]:left,ROLES[1]:right})
            entry = left or right
            row = result(doc,"socialscikit",commit,run_id,label,entry["quote"],
                         {"vote_count":int(bool(left))+int(bool(right)),"coding_upstream_commit":coding_commit,
                          "coder_evidence":{ROLES[0]:left,ROLES[1]:right},"uncalibrated":True})
            if not left or not right or label == "UNCODED" or left["review"] or right["review"]:
                row["status"]="review"
            rows.append(row)

    calc = ICRCalculator()
    icr = calc.compute_all_multilabel(*(coder_sets[r] for r in ROLES),all_themes=[t.name for t in themes])
    write_json(root / "icr.json",asdict(icr))
    (root / "icr.txt").write_text(calc.format_report(icr,lang="zh",multilabel=True),encoding="utf-8")
    write_json(root / "votes.json",votes)
    write_json(root / "differences.json",disagreements)
    bundle = Exporter().export(merged,themes,source_label="pilot whole source units")
    # The exporter uses a numerical default when no coder confidence was
    # provided. A blank records that this study did not elicit numeric confidence.
    if "置信度" in bundle.excerpts_df.columns:
        bundle.excerpts_df["置信度"] = None
    bundle.excerpts_df.to_csv(root / "excerpts.csv",index=False)
    bundle.cooccurrence_df.to_csv(root / "cooccurrence.csv")
    (root / "memo.md").write_text(bundle.memo_text,encoding="utf-8")
    from socialscikit.qualikit.segmenter import TextPosition, TextSegment
    from socialscikit.qualikit.segment_extractor import ResearchQuestion

    # QualiKit's project viewer takes one raw text. Preserve the boundaries of
    # its whole-source units and retain a mapping back to each local coordinate.
    raw_text = "\n\n".join(d["text"] for d in documents)
    ui_segments, offsets = [], []
    offset, line, paragraph = 0, 1, 0
    for i, doc in enumerate(documents):
        text = doc["text"]
        position = TextPosition(line, line+text.count("\n"), offset, offset+len(text), paragraph)
        ui_segments.append(TextSegment(i, text, position))
        offsets.append({"document_id":doc["document_id"], "project_char_start":offset,
                        "project_char_end":position.char_end})
        offset = position.char_end + 2
        line = position.line_end + 2
        paragraph += len(text.split("\n\n"))
    question = ResearchQuestion("RQ1", book["question"], [t.name for t in themes])
    project = save_project({"ql_lang":"zh", "ql_raw_text":raw_text, "ql_segments":ui_segments,
                            "ql_rqs":[question], "work_project_offsets":offsets,
                            "work_units":votes,"work_icr":asdict(icr),
                            "work_codebook":book,"work_disagreements":disagreements,
                            "work_source_texts":{d["document_id"]:d["text"] for d in documents}})
    restored = load_project(project)
    if (restored["work_units"] != votes or restored["work_disagreements"] != disagreements
            or restored["ql_rqs"] != [question] or restored["ql_segments"] != ui_segments
            or any(restored["ql_raw_text"][seg.position.char_start:seg.position.char_end] != seg.text
                   for seg in restored["ql_segments"])):
        raise ValueError("SocialSciKit native project export failed round-trip verification")
    (root / "project.json").write_text(project+"\n",encoding="utf-8")
    write_rows(root / "results.jsonl",rows)
    receipt(root,"socialscikit",commit,run_id,documents,exchange_dir,request_ids,
            ["socialscikit/core/icr.py","socialscikit/core/llm_client.py","socialscikit/qualikit/consensus.py",
             "socialscikit/qualikit/exporter.py","socialscikit/core/project_io.py"],
            "ICRCalculator.compute_all_multilabel; ConsensusCoder._majority_vote; Exporter.export; save_project/load_project",
            "Consumes the original two independently authored Work coding tables. SocialSciKit performs deterministic ICR, vote counting and export, without creating a model client. Unused tiktoken import uses the upstream optional-dependency fallback.")
    return {"tool":"socialscikit","upstream_commit":commit,"rows":len(rows),"items":len(votes),
            "code_disagreements":sum(d["code_disagreement"] for d in disagreements),
            "flag_disagreements":sum(d["flag_disagreement"] for d in disagreements)}
