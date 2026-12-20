# Thread ZH-890E2B0923

## ZH-890E2B0923

Metadata: {"source_id": "ZH-890E2B0923", "thread_id": "ZH-890E2B0923", "kind": "article", "year": 2026, "meta": "{\"author_key_hash\":\"8b7e71fac7edc18766ca\",\"platform\":\"zhihu\"}", "sha": "bf64dcf099774dc1462f6e8fa9dbc813eff9149087233902fb840e0993025df1"}

[ZH-890E2B0923#title:0001]
试题解析 | 2026 年中科院数院夏令营 | 数学分析部分题

[ZH-890E2B0923#text:0001]
稍微写下题目防止脑袋生锈．问题　对于实数  ，令  求实数  ，使得  分析　估阶题．求和中有结构  ，于是考虑用 Poisson 求和公式．证明　首先  这里  ．令  则  现在需要计算  的余弦变换并估计  的关于  的增长情况．我们先给一个引理：引理　我们有  当  时，  注意到  以及  所以由 Lebesgue 控制收敛定理可得  于是  当  时，  于是  令  则  首先  注意到  所以积分可得  这样由 Poisson 求和公式就有  这给出了  作为推论，  且  我们得到了更强的结论．  问题　设  ，定义  证明：对任何实数  ，存在一个半径为  且圆心到原点距离为  的圆盘区域  ，使得  分析　回忆如何证明  存在零点．这只需对  在  上用 Rolle 定理．积分版本的思路类似．证明　考虑函数  则  ，且  注意到  ，所以由Rolle 定理可知存在  使得  ．现在令  ，则  证毕．

## ZH-890E2B0923:comment-0001

Metadata: {"source_id": "ZH-890E2B0923:comment-0001", "thread_id": "ZH-890E2B0923", "kind": "comment", "year": null, "meta": "{\"parent_comment_id\":null,\"speaker_metadata\":{\"is_author\":null,\"masked_nickname_hash\":\"58b11ec8ab651c65\",\"sub_comment_count\":\"1\"}}", "sha": "ab7483c60d7d7bb4f0416a079c0236807bfec81d3db5d2ce5df89bb933543738"}

[ZH-890E2B0923:comment-0001#text:0001]
第一题积分估计就行精读也和你类似，普特南原题，可见我24年知乎

## ZH-890E2B0923:comment-0002

Metadata: {"source_id": "ZH-890E2B0923:comment-0002", "thread_id": "ZH-890E2B0923", "kind": "comment", "year": null, "meta": "{\"parent_comment_id\":null,\"speaker_metadata\":{\"is_author\":null,\"masked_nickname_hash\":\"8b7e71fac7edc187\",\"sub_comment_count\":\"0\"}}", "sha": "5f26dab8ccfae74740c1baffc736d66ce4d0847256dc98c104c480f2e7dda9d7"}

[ZH-890E2B0923:comment-0002#text:0001]
引理在$\hat{f}(0)$的估计中完成了证明，并自动迁移到对$\hat{f}(k)$的估计中。回头发现其重要性于是显式写出。[知乎益蜂]
