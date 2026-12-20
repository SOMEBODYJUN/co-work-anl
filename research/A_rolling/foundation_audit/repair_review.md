# Independent K0 Foundation Repair Review

- Scope: independent readback of production K0 `semantic_records` and `blocks`, followed by review of `repair_proposal.json` and `repair_report.md`.
- Production DB modified by this review: **no**.
- Formal article started by this review: **no**.
- Production DB hash at review: `4be938f07e3d2d3c7ab6cadb5ead0d20b477aec023476956f413c5a918415839`.
- Proposal recorded pre-repair hash: `4be938f07e3d2d3c7ab6cadb5ead0d20b477aec023476956f413c5a918415839`.
- Overall verdict: **ACCEPTED FOR APPLICATION**.

This accepts the proposal as a repair patch. It does not apply the patch and does not authorize the first formal article. The article gate stays blocked until application, readback, and supervisor confirmation are complete.

## Independent checks

The reviewer independently confirmed all 22 missing records at `seq=0`, compared each proposal source block and excerpt to the production `blocks` table, checked that each proposed record remains `status=open`, and verified that the proposed data adds only `evidence_status` while preserving original fields. All 13 claim registrations were resolved against the production `claims` and `reports` tables. Each exact `claim_id/version → report_id@version` matched, and each has zero K0 semantic links. No semantic link is proposed or fabricated.

## 22 evidence-status repairs

| # | record_id | proposed evidence_status | verdict |
|---:|---|---|---|
| 1 | `p05-02-guidance-not-ability` | 熟人转述与评论者自述；作者评价及竞争解释分开，机制未独立验证 | **ACCEPT** |
| 2 | `p05-03-specific-feedback` | 评论者自述的反馈与推荐经历；后续结果和净作用未核 | **ACCEPT** |
| 3 | `p05-04-work-time` | 评论者自述的任务、付酬与时间体验；培养效果和学位结果未核 | **ACCEPT** |
| 4 | `p05-05-assistant-work` | 评论者自述与作者亲历分别保留；工作性质、负荷与培养效果未独立验证 | **ACCEPT** |
| 5 | `p05-06-self-management` | 评论者自述的行动与自评；客观能力和结果未核 | **ACCEPT** |
| 6 | `p05-07-outside-doctorate-plan` | 评论者自述的导师态度、计划与平台；报名、录取和留读结果未核 | **ACCEPT** |
| 7 | `p05-08-support-menu` | 评论者自述的资源与意向菜单；实际交付、接收和使用未核 | **ACCEPT** |
| 8 | `p05-09-known-endpoints` | 评论者自述的毕业、求职与实习支持；岗位和实习端点未核 | **ACCEPT** |
| 9 | `p05-10-identity-stages` | 评论者自述及语境推断分别保留；身份、学位和培养结果未核 | **ACCEPT** |
| 10 | `p05-11-csc-questions` | 评论者问题、个人准备自述与规则记忆转述分层；资格、获批和成行待核 | **ACCEPT** |
| 11 | `p05-13-novice-support` | 作者本人科研过程与结果自述；指导作用和产物正式状态未核 | **ACCEPT** |
| 12 | `p05-14-trial-choice` | 作者本人时序、选择与结果自述；选择因果及院校规则未独立核验 | **ACCEPT** |
| 13 | `p05-15-meetings-feedback` | 不同评论者与作者自述分别保留；反馈作用及退学结果未核 | **ACCEPT** |
| 14 | `p05-16-no-lab` | 评论者在读状态、资源与计划自述；规则和退学结果未核 | **ACCEPT** |
| 15 | `p05-18-intern-permission` | 作者/评论者自述与见闻转述分层；许可规则、审批和结果未核 | **ACCEPT** |
| 16 | `p05-19-information-formation` | 两位作者的调查过程与后知信息自述；认知变化的因果作用未核 | **ACCEPT** |
| 17 | `p05-20-competing-explanations` | 作者熟人转述与评论者解释、推测分开；结果关联和净因果未核 | **ACCEPT** |
| 18 | `p05-21-current-source-coverage` | 采集结构、作者/评论者自述与研究者查询结果分层；身份、关系和规则未补 | **ACCEPT** |
| 19 | `p05-22-legacy-reuse` | 评论者自述与旧报告引用的历史证据分层；不同主体已区分，旧报告适用性待持续核 | **ACCEPT** |
| 20 | `p05-23-rhetorical-candidate` | 作者互文/概括性叙述与评论者低细节引述分开；无具体主体、项目或年份，待核 | **ACCEPT** |
| 21 | `p05-24-support-control` | 评论者自述与未具名见闻分别保留；具体动作和后果未核 | **ACCEPT** |
| 22 | `p05-25-future-choice-line` | 评论者本人状态、选择和材料障碍自述；规则、放弃/入学/就业结果未核 | **ACCEPT** |

Every row above passed the source-block readback. The status remains `open`; the labels distinguish self-report, retelling, interpretation or query result and explicitly leave mechanism, outcome, identity, rule or causal claims unresolved where the source does not establish them. In particular, `p05-21-current-source-coverage` labels coverage counts as researcher-query results and does not turn missing identity/relation/rule information into facts.

## 13 inherited claim registrations

| claim | version | exact report ref | K0 semantic links | verdict |
|---|---:|---|---:|---|
| `A-ADVISOR` | 6 | `LEG-A-ADVISOR@6` | 0 | **ACCEPT** |
| `A-COURSE-ACCESS` | 1 | `LEG-A-COURSE-ACCESS@1` | 0 | **ACCEPT** |
| `A-CULTIVATION-OPTIONS` | 1 | `LEG-A-CULTIVATION-OPTIONS@1` | 0 | **ACCEPT** |
| `A-DEGREE-CHANNELS` | 1 | `LEG-A-DEGREE-CHANNELS@1` | 0 | **ACCEPT** |
| `A-RECOMMENDER-DELIVERY` | 1 | `LEG-A-RECOMMENDER-DELIVERY@1` | 0 | **ACCEPT** |
| `A-SUMMER-RIGHTS` | 3 | `LEG-A-SUMMER-RIGHTS@3` | 0 | **ACCEPT** |
| `A-SYSTEM-DEADLINES` | 4 | `LEG-A-SYSTEM-DEADLINES@4` | 0 | **ACCEPT** |
| `A-TRANSCRIPT-VERSIONS` | 1 | `LEG-A-TRANSCRIPT-VERSIONS@1` | 0 | **ACCEPT** |
| `A-WORK-OFFER` | 1 | `LEG-A-WORK-OFFER@1` | 0 | **ACCEPT** |
| `B1.3.5` | 2 | `LEG-B1.3.5@2` | 0 | **ACCEPT** |
| `B2-J` | 2 | `LEG-B2-J@2` | 0 | **ACCEPT** |
| `B2-P` | 2 | `LEG-B2-P@2` | 0 | **ACCEPT** |
| `B2-T` | 3 | `LEG-B2-T@3` | 0 | **ACCEPT** |

The registrations are inheritance metadata only. They do not create semantic links, do not regenerate claims, and do not alter the 39 current claims or their 86 historical versions.

## Remaining required steps

1. Apply the accepted `evidence_status` additions transactionally to the K0 database.
2. Persist the 13 inheritance registrations in the designated foundation-audit metadata location, preserving the exact report references and zero-link status.
3. Read the modified records back, verify source blocks, open status, claim/report references, and database integrity.
4. Have the supervisor seat confirm the post-application result and only then release the first-article gate.

**Review conclusion:** the repair proposal is internally and evidentially sound and may be applied. The first formal article remains blocked until the application and supervisor confirmation are finished.
