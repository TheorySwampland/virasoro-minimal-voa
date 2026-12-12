# Prior work and version record · 文献与版本

The search was bounded to identifiable public sources and records available on 12 December 2026 UTC. The purpose is to separate the input theorems from the proposed argument, without asserting priority. References in both articles are shared in [reference.tex](tex/reference.tex).

检索限于 2026 年 12 月 12 日 UTC 可读的题面、论文、源码、题录及引用记录。检索结果不能证明其他证明不存在。本稿的核心是式 (4.3) 与第 5 节的仿射定号论证，沿用既有转移、模型与奇异向量计数。

## Problem and correction · 原题与修订

* The private snapshot of *Theoretical Physics Research Atlas* at `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` contains problem 28, *Graded unitarity of $(2,q)$ Virasoro minimal VOAs (corrected parity)*. The recorded statement matches it byte for byte. Its Git blob is `1bd677f5d9e5939ad52b8f821d32808dce9760cf`. The statement is about the simple vacuum quotient for all odd $Q\ge5$ at all weights and steps.
* [Arabi Ardehali, Beem, Lemos and Rastelli v2](https://arxiv.org/html/2507.23781v2), Eqs. (2.10), (2.30), (2.32)–(2.33), (3.11)–(3.12), (4.7). The [journal PDF](https://link.springer.com/content/pdf/10.1007/JHEP06%282026%29075.pdf#page=15) also prints the exponent $h+d/2$ in Definition 2.2(i). At $d=0$, $L_{-3}\Omega$ distinguishes that exponent from $2h+d$. The article adopts the explicit Atlas repair. No corresponding author-issued correction was located in the versions and [journal record](https://doi.org/10.1007/JHEP06(2026)075) consulted.
* The locked word challenge at `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` has SHA-256 `ba4f25578c174ab59a7bbd449163c93d2863d046eea1471c235d2966e6466d43`. Appendix A spells out both quantifiers. The supplied [definition](lean/ResearchAtlas/Atlas0028VirasoroGradedUnitarity/Definition.lean) is sufficient for the partial formalization. Theorem 1.1 states the problem independently. The original definition is available in the [paper by Arabi Ardehali, Beem, Lemos and Rastelli](https://arxiv.org/abs/2507.23781v2).

## Scholarly comparison · 学术工作

| Reference | Relevance and boundary |
| --- | --- |
| [Kent (1991)](https://arxiv.org/pdf/hep-th/9204081#page=3) | Eqs. (3)–(4) give one signature per weight. A total index does not determine nondegeneracy and signs on a specified flag. |
| [Kaufmann (1995)](https://arxiv.org/html/hep-th/9405041) | §§3 and 4.2, Eqs. (3.10)–(3.14) and (4.4)–(4.6). Filtered orthogonal decomposition and sign conjecture for the irreducible sectors. Reversing mode signs and moving $L_{-1}$ off the vacuum gives the case treated here. The finite computations in (4.4) do not imply the conjecture. |
| [Rösgen and Varnhagen](https://arxiv.org/pdf/hep-th/9501005v3#page=11) | Eq. (3.5) discusses Nahm's signed series. Section 7 derives the vacuum series as a consequence of each layer's sign. |
| [Feigin, Nakanishi and Ooguri](https://doi.org/10.1142/S0217751X92003793), [Salazar v3](https://arxiv.org/html/2405.07126v3) | The basis, refined dimensions and unsigned character are prior results. Salazar's Theorem 0.1, §2 and §5 apply at $s=m+1$, $i=1$. The sign specialization is at length variable $-1$ with no $-c_Q/24$ shift. |
| [Arabi Ardehali et al.](https://arxiv.org/html/2507.23781v2), [Kulkarni v1](https://arxiv.org/html/2611.17403v1) | The former distinguish determinant restrictions and sufficiency in §§3.3 and 4.3. The latter studies good filtrations and necessary conditions on affine levels under stated filtration hypotheses. |
| [Beem and Garner](https://arxiv.org/html/2509.10364v1), [Jiang](https://arxiv.org/html/2603.29829v1) | Theorem 4.1 of the former preserves a graded-unitary structure under input and action hypotheses. The latter derives an index prescription motivated by physical unitarity. Its special index in Eq. (5) also changes a weight variable. |
| [Popov and Rastelli v5](https://arxiv.org/abs/2611.06616v5), [LeanVOA v1.1](https://github.com/Fedor-Popov/Lean_VOA/tree/faedf8eb9e3fe275d3ac09e645aac694e496e965) | The simple-affine-to-Virasoro theorem is conditional. The auxiliary theorem is for a universal factor at level below $-2$. An independent radial theorem covers lengths through two. The model and singular-vector bound precede the use of affine positivity. See the [dependency map](mapping.md). |
| [Maintained LeanVOA fork](https://github.com/jcguu95/Lean_VOA/tree/72b113f91d3cf4a9e9ea24ea5ab9a711db2a36a1) | The [final transfer](https://github.com/jcguu95/Lean_VOA/blob/72b113f91d3cf4a9e9ea24ea5ab9a711db2a36a1/VOA/Maintained/Examples/Examples/TwoSeriesGenIncl.lean) still has the simple-affine hypothesis. The [length-two audit file](https://github.com/jcguu95/Lean_VOA/blob/72b113f91d3cf4a9e9ea24ea5ab9a711db2a36a1/scripts/audit/GradedUnitarityLengthTwoAxiomAudit.lean) names a bounded theorem. The article cites the original v1.1 release. This supplement does not redistribute the maintained fork. |
| [Ait El Manssour and Pogudin v4](https://arxiv.org/pdf/2111.10446v4#page=8) | Proposition 4.2 and its proof give a precedent for the exterior separation and spaced groups used in Appendix B. The appendix supplies the rational substitution, simultaneous pole cancellation and resulting degree estimate. |

还查阅了 INSPIRE 对 [Arabi Ardehali 等](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A2955873)、[Popov 与 Rastelli](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A3222788)、[Kaufmann](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A37951) 和 [Kulkarni](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A3228631) 的被引记录。查询时分别为 14、1、5、0 项。检索还包括 Virasoro、graded unitarity、boundary admissible、signature character、Kaufmann、Nahm 及其组合。总签名、给定滤过下的必要条件和带幺正性输入的保性定理分别处理。

## Public collection · 公开项目

| Collection and fixed source | What was checked |
| --- | --- |
| [OpenAI Math](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) | Entry 065 concerns Gromov–Witten descendants. The [scope of 280](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/280.md) and [actual main declaration](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/RepresentationTheory/VertexAlgebra/MinimalComparator.lean#L676-L686) require a unitary structure, simplicity and strong rationality to obtain energy bounds, locality and a conformal net. Here the normalized stress-tensor value is negative. |
| [Anthropic formal-math](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) | No matching graded sign assertion was identified in the listed projects and statements. This was a catalogue check. |
| [Google DeepMind Formal Papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) | The [manifest](https://google-deepmind.github.io/formal-papers/data/manifest.json) at 2026-12-11 23:24:31 UTC and [open catalogue](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json) contained 24,807 items. A title search for Virasoro, vertex algebras and graded unitarity led to the [unitary holomorphic rationality theorem](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2303.12268/Papers/arxiv_2303_12268/Rationality.lean#L716-L724), which assumes unitarity and holomorphicity. Catalogue SHA-256 was `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec`. |
| [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec) | No matching entry in the README or in the 2,633 paths checked for Virasoro, vertex algebra, vertex operator, Kac–Moody or unitarity terms. |
| [Hexagon](https://hexagonmath.org/api/v1/works?q=Virasoro&limit=100) | Six Virasoro hits covered modular bootstrap, gaps and other vertex operator algebra constructions. [Graded unitarity](https://hexagonmath.org/api/v1/works?q=graded%20unitarity&limit=100), [graded-unitary](https://hexagonmath.org/api/v1/works?q=graded-unitary&limit=100) and [Kaufmann](https://hexagonmath.org/api/v1/works?q=Kaufmann&limit=100) returned no entries at the time of the query. |

以上核对的覆盖面从题录到具体声明不等。公开的 OpenAI 和 DeepMind 相关定理把通常的幺正性列为前提。Anthropic、Formal Conjectures 与 Hexagon 的上述检索没有找到覆盖本题的条目。未据此判定首创权。

## Manuscript provenance · 稿本依据

The earlier study at `47256158d79266eae56cdcea295379985c97d737` recorded results up to length four and finite-weight computations in special models. No low-length assertion or numerical certificate from that study serves as an input to the all-length argument. Its radial and plane comparison reappears in Section 6. The main argument follows the proof and interface at `3b2c24f57bdceb0c8ec527e645aa81baaaf49221`. The two checks focused on the truncated induction and the external hypotheses. These are provenance identifiers for the review copy. The manuscript states the mathematical argument without requiring access to those records.

| Source | SHA-256 |
| --- | --- |
| `proof.md` · 主证明 | `47777367b799f69a829c1b34c39917f1aec9b13e4f7f441b05846ab084bb0821` |
| `interface.md` · 接合论证 | `da8ed18a98f1c4074a3db7ac4912dd862f3fe4662bc1db58973953926be44fcf` |
| `virasoro-proof.md` · 流模核查 | `afda2ae27d95e9600f14b5a94adc73abfdaf687114107491816c306f95ed7b44` |
| `virasoro-update.md` · 上游核查 | `96007245f45073fcb44cd37016c72ce423e048c09afd9c010222485f9df34799` |
| `height.md` · 插值 | `f4d86832834f48007403fecff2a1331a22b03b3e13ddb7e987c0fc807d991fb1` |

旧研究中全部权的低长度结论和固定参数的有限权结果均未当作全题依据。正文取用的是后续稿本及其两份核查中的论证。第 4 节保留截断矩形的相消项，第 5 节在最低权方向上分别排除两种核，第 6 节与附录 A 补齐平面型和原题代表元的量词。
