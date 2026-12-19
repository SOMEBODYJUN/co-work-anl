# SIAM Journal on Optimization submission note

## Package

- `main.tex` is the English manuscript draft.
- `main.pdf` is the compiled 11-page PDF produced by Tectonic.
- `references.bib` contains the cited literature.
- `../../code/siopt_distance_profile/profile_experiments.py` is the deterministic reproduction script and `../../code/siopt_distance_profile/results.json` records its output.

## Central result

The paper treats the distance profile

\[
q_{y,v}(\tau)=\operatorname{dist}(y+\tau v,S)^2/\|v\|^2,
\qquad H_{y,v}(\tau)=q_{y,v}(\tau)-\tau^2.
\]

The exact secant identity, the curvature-enhanced two-branch compensation theorem, and the sharp threshold are stated with their quantifiers and equality constructions. The saddle-point and critical Chambolle–Pock sections use existing complete proofs from the PPA branch and state the model assumptions explicitly.

## Checks completed

- `python3 research/code/siopt_distance_profile/profile_experiments.py` passed.
- Tectonic compiled `main.tex` and ran BibTeX. The PDF has 11 pages.
- The theorem audit in `research/ppa/audit_theorem.md` independently rederived the profile algebra and threshold.
- The literature boundary in `literature_boundary.md` and the red-team report in `research/ppa/reviewer_blockers.md` were read before freezing the manuscript wording.

## Scope retained deliberately

The profile theorem is a sharp one-step theorem. It does not claim that a profile bound alone supplies global proximal solvability, full Minty coverage, or a physical lifting theorem. The orbit result requires a complete relation and a verified projection-drift condition. The application sections keep their own coverage and regularity assumptions. The manuscript does not claim a first general nonmonotone PPA theory, a universal last-iterate theorem, or a general ADMM/DR theorem.
