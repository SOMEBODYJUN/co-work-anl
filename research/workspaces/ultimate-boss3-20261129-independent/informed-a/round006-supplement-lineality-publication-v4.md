# Round 006 supplementary review of the separate V4 registrations

**Verdicts. Approve the rigidity freeze and approve the refinement freeze**, each for its own single registered object. This exact-delta check by `/root/boss3_absolute_r006` is part of informed-a round 006. I reuse the A5 mathematical verdict on the unchanged proof and its V2 registration objects.

For the run `ultimate-boss3-20261129-independent`, let R denote its directory in `research/runs`, and W its directory in `research/workspaces`. Revision names and SHA-256 file hashes are listed separately.

| Frozen input or batch | SHA-256 of file |
|---|---|
| R/studio/freezes/BOSS3-EFFECTIVE-LINEALITY-V4-RIGIDITY-d9ee56ca8195/d760dae3438731c5ea1b9599f22949aa4292de2c4b76c1a55723e511a0bb829f.json | `814c75e10eb125d9ced6907a1cde6a5d3694264fb745eac26235b236a6cd3c2d` |
| R/studio/artifacts/BOSS3-EFFECTIVE-LINEALITY-V4-RIGIDITY/d9ee56ca81958ad2201adb6d9a414f39092e3dc4f733a5f4d95f711783076ada.json | `8a91edf359b7cfdbeefe8e33936997c5e557658caa5289a841ee45c226223a2a` |
| W/records/effective-lineality-v4-rigidity-registration.json | `a551b25dab0620a3bcfc0d664845c069f2ee9a2fc678e9088229b75628827521` |
| R/studio/freezes/BOSS3-EFFECTIVE-LINEALITY-V4-REFINEMENT-699c224c0ad7/941bfa9b0186632527e5a55edb88cd1fc52dedb684cb1bae94960d6ff18e5e24.json | `1474093f43cfa55ecc5243406db4d3ec30eef810c7ff45bd82efc0368efa4297` |
| R/studio/artifacts/BOSS3-EFFECTIVE-LINEALITY-V4-REFINEMENT/699c224c0ad7a00950aba3372112c4ed0e0ec6e51e46cde4a6504234a383b31c.json | `f4b5589b8765272dd643b360291ce255871246da0e80b31fee3a493e39a4f734` |
| W/records/effective-lineality-v4-refinement-registration.json | `9c4bb2db9e70119eb64c0f1a6581e380862cb1fda14dbf269bd3c4e1bf4f887c` |
| W/records/effective-lineality-publication-v2-registration.json | `e11819625895bca0ff2546ecbaaa383ce53591eedb53890c20f1c44b7d070d3d` |
| W/informed-a/round005-review-lineality-trace.md, theorem decisions and §7 | `13513280a6ec35ab354035f132b3e8c128e5209774d638ee4939ae9cc9ae3406` |
| W/informed-a/round006-supplement-lineality-publication-v3.md | `a075d9dc54dff398a1cfb9698d354490932b30179cfd0d0877e5436ee3d08f5c` |

I read both V4 wrappers and their artifacts and recalculated the artifact reference and all 16 content references for each. The canonical body and the artifact-note copy both hash to `b763a3a0f4a9cf34a7dbd5e822dd852334da6a85deb6f75a836fcb13d363a7a3`. I compared the two selected objects against the complete approved V2 batch as parsed JSON and also as raw UTF-8 slices from the opening brace to the matching closing brace of each object. Combining the slices in their original order exactly reconstructs the two V2 object slices. Rigidity is 4,693 bytes with SHA-256 `7d665abd7dec81da9f2e3e34534d975923717a190950c14a753c479e45e9fb20`. Refinement is 4,450 bytes with SHA-256 `d9db19c6b347c516c95148f9a1c9ca3a4c5dcf1210ee64e2435956037e812ea3`. Each materials array retains the old paths, hashes, disposition, reasons and order. Only the referenced object IDs narrow to that batch's one object. The schema and empty edge list agree.

V4 rigidity pairs artifact state `established` with object truth status `proved`. Its sole claim is Theorem 5.1 on connected-fibre projective contractions of normal complex quasi-projective varieties with Q-factorial source, and actual effective movable lineality. V4 refinement pairs `conditional` with `conditional`. It requires an existing weak rational polyhedral domain on the same actual effective movable cone. The stated group in the connected case may be any specified numerical subgroup, and the disconnected case uses the full numerical group and its Stein factor. These statuses meet the state-to-object test in `tools/research_studio.py` lines 658–684. The prior V3 receipt approved its mathematical scope and evidence delta. The split also addresses the program's inability to accept its mixed-status batch. This receipt assesses these two exact registration inputs. Main owns any registry operation and its verification. Existence of the weak domain and the unrestricted A+B+C mission remain open.
