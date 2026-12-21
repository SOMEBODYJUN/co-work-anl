# Follow-up: B v1 Lemma 4.1 endpoint check

After completing and saving the independent initial review and JSON, the parent explicitly requested a check of only the B endpoint counterexample recorded in `additional_verified_checks.md`. The initial scores remain preserved.

The counterexample is valid for the exact supplied v1 definition. Page 3 defines admissibility by beta(0)=0 and beta(t)->0 implying t->0; it does not impose t->0 implying beta(t)->0. The printed definition therefore permits beta(t)=1 for every t>0 and beta(0)=0.

With f(x)=x^2, x^k=1+1/(k+1), e_k=1/((k+1)(k+2)), b=3 and w^{k+1}=2x^{k+1}, all of Lemma 4.1's assumptions hold:

- f(x^k) decreases, and f is proper, continuous and bounded below.
- |x^{k+1}-x^k|=e_k->0, giving H1 with c=1.
- |w^{k+1}|=2+2/(k+2)<=3=b beta(e_k), giving H2 including k=0.
- H3 follows from continuity, and every sublevel of f is bounded.

Yet the only accumulation point is 1, with f'(1)=2, contradicting Lemma 4.1(iii)'s assertion Omega subset Gamma. The inference from e_k->0 and H2 to vanishing subgradients needs beta to have right limit zero at zero. Admissibility as printed supplies the opposite implication only.

This is an actual false auxiliary statement in the 2024 v1 general framework, rather than a formatting concern. It reinforces the initial review's warning that the full admissible-function scope needs endpoint/invertibility assumptions. The power beta(t)=t^(q+1) used in the high-order Newton application has the necessary endpoint continuity, so the construction does not refute that application or its explicit polynomial-rate corollaries. No statement is made about an inaccessible later journal version.

Initial ratings are unchanged: A 60/68/58 (62.8), B 73/82/77 (77.4), C 78/78/64 (75.2). The new check should be included in any reconciled support assessment; the initial report remains an immutable record of the independent pass.
