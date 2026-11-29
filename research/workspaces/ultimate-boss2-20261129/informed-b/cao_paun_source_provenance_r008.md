# Which Cao–Păun text was checked

On 29 November 2026 I independently requested each of the following three official URLs over ordinary HTTPS. Each returned HTTP 200 at the requested URL. I compared each response directly in memory with the preserved source evidence, then reopened the actual archived TeX member and reran Poppler on the actual PDF. The PDF is titled *Human Variations on AI Mathematics* by Junyan Cao and Mihai Păun, has 30 pages, and identifies itself as arXiv:2611.03225v1, 2 November 2026. The official abstract links to the CC BY 4.0 license. The manuscript, derivation and numbering are the authors' work. [Abstract](https://arxiv.org/abs/2611.03225) · [Attribution](../main/cao_paun_source_attribution_r008.md) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

| Object | Bytes | SHA-256 | Check |
| --- | ---: | --- | --- |
| [Versioned PDF](https://arxiv.org/pdf/2611.03225v1) and [unversioned PDF](https://arxiv.org/pdf/2611.03225) | 388662 each | 9bbf911cbcd9efabc81a7068a07fd781ba4464a9252add7f7af816f05439ee31 | Both HTTP bodies equal [preserved PDF](../informed-a/cao_paun_sources_r008/2611.03225v1.pdf) byte for byte |
| [Versioned submission source](https://arxiv.org/src/2611.03225v1) | 28799 | 5b6d6cf94041ad70ff563e65956800299bbcbe21dfb52990999173b976311c2f | HTTP body equals [preserved tarball](../informed-a/cao_paun_sources_r008/2611.03225v1.tar.gz) |
| Main archive member | 92344 | 010880006d009fd71457d66bb4b4d9829470addb886f6ceb42768ecb83f5e966 | Streamed from tar without filesystem extraction and compared to the [saved TeX](../informed-a/cao_paun_sources_r008/new-extension_corr.tex) |
| Fresh Poppler layout extraction | 97855 | 7fff5a8a55e488303d9c6945a9105066b3ca8e8599d6f83c37f51e5a199a71cb | Equal to the entire [saved extraction](../informed-a/cao_paun_sources_r008/2611.03225v1.layout.txt) |
| Prior acquisition record | 1023 | b97d4e87564cc2224a7fb9b71bd57ab49fac9ecca7fe488d5268c4045ed3c7aa | Independently checked its four named byte objects; its timestamp is the other researcher's acquisition time. [Record](../informed-a/cao_paun_sources_r008/retrieval.json) |

The web search service supplied a 2,239-line text representation of the unversioned PDF, while its versioned PDF/TeX/HTML opens returned disabled or inaccessible for this reader. For the mathematical loci below the extracted web text agrees with the actual TeX, the local Poppler extraction, and the local rendering of the raw PDF. A different web screenshot representation under this same bibliographic identifier had been reported to use \(r_m\), a factor-two contradiction and a whole-ball sublevel inclusion. My separate web screenshot call exposed references to images with a placeholder, not raw image bytes available to authenticate. I therefore attribute that description to the preexisting comparison. I independently tested which argument is present in the *physical PDF pages* with a local raster render.

| Printed page | SHA-256 of the locally rendered PNG | Independent visual-content test |
| ---: | --- | --- |
| 11 | 269844f84d6c29b01532761eabb22f9a5f358cfdf6823401524923a01b108199 | Source's strict-gap setup and Step 1, extraction of a limit |
| 13 | 7c590aa69a1a67516e71bf28422c2047441d35b68af13e7548f8bad7bbf21886 | Corrected section and almost-every-complex-line change of variables start Step 4 |
| 14 | 018fdda0c5d99aea51593ff40256bb39748ba7955ed66dde087e5c8f8e7ceb43 | Holomorphic difference, homogeneous Taylor polynomials, measurable correction, and start of Step 5 |
| 15 | 3cd37881234d62801145b55e4bcd188cb549d0edb6ec4402c7cedfe1a355ae49 | Uniform bound on the final integral and end of §4 |

The renders above were streamed to memory with \(\mathtt{pdftoppm}\) using \(\mathtt{-f}\) and \(\mathtt{-l}\) equal to the printed page, followed by \(\mathtt{-singlefile\ -scale-to\ 1700\ -png}\). Tesseract with page segmentation 6 read the resulting pixels independently of the PDF text layer. The four source-page fingerprints are reproducibility information, not estimates or mathematical proof.

TeX lines 552–725 contain the cutoff and singular \(\bar\partial\) construction. Lines 849–873 fix the numerical pullback plus exceptional hypothesis and the normalized jet inequality. Lines 922–970 select a subsequence with an arbitrary strict gap and retain the exceptional factor in the limit. Lines 1018–1035 divide the corrected *holomorphic* section. Lines 1038–1086 use almost-every-line slices and the Taylor expansion of a holomorphic difference. Lines 1090–1141 retain the residual power of the extremizer through two Hölder inequalities. The proof in the adjacent manuscript is written from these checked hypotheses and equations; it has its own angular argument. [Mathematical verification](adjoint_jet_and_metric_r008.md)

There is a concrete objection to relying on a *positive-jet whole-ball* step. Locally in \(\mathbb C^2\) let \(\varphi(z)=a\log(|z_1|^2+|z_2|^2)\) and \(s=z_1^k\) with \(a>k/m>0\). Along \(z_2=r\), \(z_1=r^N\), the difference \(\varphi-m^{-1}\log|s|^2\) is \((a-Nk/m)\log r^2+O(1)\), which tends to \(+\infty\) for sufficiently large \(N\). A whole-ball negative sublevel assertion from that order inequality alone fails even off the zero divisor. The generic-direction proof verified in the exact PDF survives. When \(k=0\) and the extremizer is nonvanishing at the point, the small-ball argument for the zero-jet specialization is valid.

This report resolves the representation choice for the numbered result used in this return. It does not assign a submission version to an unauthenticated alternative raster and does not certify the rest of the external paper. No theorem taken from the OpenAI all-dimensional abundance manuscript is a premise.

