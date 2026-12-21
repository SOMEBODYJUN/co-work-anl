---
name: math-result-evaluation
description: Evaluate the mathematical value of a research result or optimization/variational-analysis manuscript. Use when the author asks for 成果评分、数学价值、原创性、和已有成果比较 or a score out of 100. Keep prose quality separate and ground every score in exact theorem statements and primary literature.
---

# Mathematical result evaluation

Read `references/rubric.md` before rating. This is a project-specific adaptation of the Research Grader workflow, whose provenance is in `references/provenance.json`. It has no expert-calibrated claim of universal objectivity.

1. Freeze the submitted source with its SHA-256. List exactly which results appear there. Do not award points for a different paper, a discussion, a planned application, or an unproved extension.
2. Extract the main mathematical claims with labels, hypotheses, conclusions, proof locations and dependencies. Preserve the distinction between operator graphs, selected resolvent branches, genuine residuals and selected graph values.
3. Check the closest primary papers. For each claimed advance compare the same mathematical objects, assumptions, parameter range and conclusions. Mark unavailable prior-art comparisons as unresolved.
4. Give three independent readers the identical anonymized source and rubric when subagents are available. Assign rigor, originality and reusable-value lenses. Each reader scores every dimension. Do not circulate their conclusions before they submit. If independent readers cannot run, disclose that one model made the assessment.
5. Verify decisive objections independently. A proof gap, a false statement and an established theorem are different evidence states. Give a complete counterexample before declaring a statement false. A successful finite computation is supporting evidence only.
6. Reconcile the reviews without trying to secure approval or a target score. Preserve the original scores and explain any final adjustment. Weight originality 40%, intrinsic mathematical value 40%, and mathematical support 20%. Prose and presentation carry zero weight.
7. Save a report and structured ratings. Use `scripts/calculate_score.py` for arithmetic. State what was checked, what remains unverified, the strongest contribution, and the main reason the score is not higher. A rating is a documented judgment, not an acceptance probability or a person assessment.

Do not revise the manuscript during a review unless the author requests revision. Do not require numerical or industrial experiments for a theoretical contribution. Do not claim a novel theorem merely because no predecessor was found. Do not count three readers of one model as three externally independent experts.
