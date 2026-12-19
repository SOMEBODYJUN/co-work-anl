# Distance profiles for nonmonotone proximal point methods

This directory contains the English SIAM Journal on Optimization submission draft built around the distance-profile object

\[
q_{y,v}(\tau)=\frac{\operatorname{dist}(y+\tau v,S)^2}{\|v\|^2},
\qquad H_{y,v}(\tau)=q_{y,v}(\tau)-\tau^2.
\]

The main theorem is a sharp one-dimensional compensation theorem for a strongly concave profile.  The paper also records the exact secant identity, the convex-set step-size phase transition, a preconditioned extension, and two structured applications already proved in the PPA research branch.

## Build

```bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The manuscript is a submission draft.  Its claims are deliberately limited to results whose assumptions and proof routes are explicit in the repository.  The red-team report, numerical checks, and the exact source hashes are recorded next to the manuscript when the review round closes.
