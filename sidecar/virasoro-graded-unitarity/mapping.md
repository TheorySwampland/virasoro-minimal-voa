# Proof map · 证明与证据对照

**Theorem 1.1 is a paper candidate for the full problem.** The companion Lean project contains restricted theorems and conditional steps. It does not contain a Comparator-accepted proof of Theorem 1.1.

**定理 1.1 是全题纸面候选。** 随附项目有已编译的受限范围定理和带前提的中间推导。没有整题的 Comparator 验收结果。下表中的编号对中英文相同。

## Statement · 题面

The [public problem](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/28-virasoro-graded-unitarity.md) uses $q$ for the **target**. The paper writes it as $Q$. The outward-facing tests use the [unchanged word definitions](lean/ResearchAtlas/Atlas0028VirasoroGradedUnitarity/Definition.lean), with $Q$ again named $q$ in that file. The first test is inclusion of radicals in (A.2), the second is the strict sign implication. The two statement reviews apply to the formulation alone.

| Position | Identification in the paper | 中文核对 |
| --- | --- | --- |
| [§1](tex/problem.tex), (1.1)–(1.4) | $Q$ odd, $Q\ge5$, $h,p\ge0$, $d=0$, $\rho^2=1$, normalized vacuum, $z-w=\mathrm{i}$ | 原题的 $q$ 记为 $Q$。偶扇区由 $(-1)^{2h+d}$ 确定，新层符号为 $(-1)^p$。 |
| [§2](tex/affine.tex), (2.1)–(2.7) | $t=(Q-5)/2$, $m=t+1$, $q=2m+1=Q-2$, $k=-2+2/q$, $\kappa=-3-2/q$ | 简单仿射因子是书中的 $A$，本文记作 $U$。辅助普遍因子按普通流长计数。$Q=5$ 时取 $t=0$。 |
| [§6](tex/plane.tex), (6.1) | $S(a,b)=\beta(a,\rho b)$, $K(a,b)=\beta(\rho a,b)=S(b,a)$, $B_h(a,b)=\sum_s S(L_1^s a,L_1^s b)/(s!)^2$ | 径向实结构的两个槽约定互为转置。$B_h$ 的第零项给严格性，$W_{p,h}=W^S_{p,h}$。 |
| [A](tex/word.tex), (A.1)–(A.2) | $u_i\mapsto -2-u_i$, weight $\sum_i(2+u_i)$, strict earlier-step support $\ell(u)<p$. | 第一个根是全部同权字上的径向根 $\ker\pi$。第二个根是平面型限制在一步后的根。后者恰等于前者与该步之交。 |

## Mathematical input · 数学输入

The [Popov–Rastelli article](https://arxiv.org/abs/2611.06616v5) and [LeanVOA v1.1](https://github.com/Fedor-Popov/Lean_VOA/tree/faedf8eb9e3fe275d3ac09e645aac694e496e965) are distinct citations. All links below use revision **faedf8eb9e3fe275d3ac09e645aac694e496e965**. The descriptions are based on the published statements and their hypotheses. No fresh replay of that library is claimed.

### Theorem 2.1 · 条件转移

* [Final transfer](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesGenIncl.lean#L299-L306) and the [dictionary in Chapter L29](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/Notes/Textbook/chapters/L29.tex#L2759-L2816) give `VOA.TwoSeries.JetPoincareTwo.twoSeries_gradedUnitary_of_affine_final` with argument $t$. Its outstanding input is $h_A$, graded unitarity of the actual simple affine quotient for [this flag, form and compact conjugation](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesAffine.lean#L34-L108). The conclusion concerns every step on the simple Virasoro quotient with [the partition real structure](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesAffine.lean#L163-L165).
* [Layer and positivity definitions](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Core/GradedUnitarity.lean#L464-L558) specify bilinear orthogonality and sesquilinear positivity. Stability of the steps under $\rho$ and (2.4) identify both conventions. [Independent Virasoro result through length two](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/VirasoroLengthTwoLayerPositive.lean#L743-L758) takes index $m+1$ for the target charge. It concerns the radial flag.
* 上游定理要求修正滤过下的仿射正性。本文定理 2.2 在纸面上处理这个条件。在前提成立以前，不能借用带同一前提的全权分层位移结论。§4 的负模只在源权与目标权都不超过归纳上限时使用。

### Lemma 3.1 · 独立的奇异空间界

The assertion about the actual quotient is a **composition**. Some early file comments record an earlier open status. The companion [Chapter L29](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/Notes/Textbook/chapters/L29.tex#L2967-L2987) explains the later dependencies.

1. [The quotient and currents](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesKoszulGr.lean#L34-L88) identify the degree-$p$ quotient and the induced nonnegative modes. The [singular space](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesSocleDualCore.lean#L44-L53) uses $f_0$ and charge $-2j$. It counts lowest-weight vectors.
2. [Slice theorem](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesArakawaUnconditional.lean#L505-L511) with [slice detection](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesDSSlice.lean#L359-L365) at $t=m-1$ gives detection on the base point of the symbol model. The [cyclicity argument](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesStrictWords.lean#L278-L287) and [character comparison](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesModelCharEndpoint.lean#L97-L111) give the [strict linear injection](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesStrictEndpoint.lean#L309-L345) used in (3.3). This uses properties of $M(2,2m+1)$, prior to the final transfer to $M(2,2m+3)$.
3. The [arrangement inclusion](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesGenIncl.lean#L282-L290) supplies the hypothesis of the [restricted degree range](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesArrangementSym.lean#L225-L229). The [reduction using the zeroth jet](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesPoincareZero.lean#L260-L269) and [remaining degree cases](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesHighDegSucc.lean#L433-L446) imply [model membership](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesHighEndpoint.lean#L102-L106), hence [the model bound](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesModelSocleEndpoint.lean#L229-L240).
4. Restrict the injection to the lowest-weight singular space. The [pullback](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesSpectrumModel.lean#L88-L97) gives the [rank inequality](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesSocleDual.lean#L145-L154) for the actual quotient. [The label and degree](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesInvariantsSocle.lean#L278-L300) give (3.2). No claim of equality is needed.

上述四步均不使用仿射分级幺正性。第 2 步只需逐层保权并交织非负流的线性单射。第 3 步的排列理想假设已有证明。把第 2 步的单射限制到式 (3.1) 的空间即得上界。另一条路线由[附录 B](tex/interpolation.tex) 直接从第 2 步推出引理 3.2 所需的不等式。附录 B 的插值没有列作已形式化结果。

### Theorem 2.2 · 仿射定号的新增步骤

The [current-system nondegeneracy argument](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/AffineSl2BelowCriticalNoWall.lean#L290-L301) is used in Lemma 4.1. The proof presented here then truncates at the induction weight, contracts the mixed commutator in the **full rectangle** in (4.4), and obtains the sum of squares (4.3). The lower-weight inner product selects a negative lowest-weight vector if one exists. The two implications in (5.4) exclude the two zero-component cases without dividing by the Casimir gap. These are the steps that supply the affine hypothesis in the manuscript.

引理 4.1 借用已有的流系统非退化论证。[§4](tex/square.tex) 的平方和与[§5](tex/sign.tex) 的负方向排除构成本文的主要论证。对 $a=0$ 的分支，非零符号给出式 (3.5) 的负差。对 $b=0$ 的分支，零模的像落入负流升层像之和，使水平作用在其正交补上平凡，差为正。这一分支无须假设负流像之和非退化。[§7](tex/signature.tex) 是定号和既有细化特征标的推论。

## Local formalization · 本稿所附形式化

See the [compilation record](lean/evidence/compilation.tsv), [direct theorem types](lean/evidence/OneMoment.txt) and [reproduction entry](lean/README.md). A compiled theorem with hypotheses establishes an implication. It cannot supply the hypotheses to itself.

| Paper | Compiled statement | Precise scope · 适用范围 |
| --- | --- | --- |
| (A.1), (6.1) | [VacuumData.matrixElement_eq and planeEntry_eq](lean/Atlas28/Moment.lean#L131-L204) | The recursive vacuum evaluator agrees with a normalized bilinear vacuum realization, including arbitrary mode insertions. 需要真空、对易和伴随公理。有理延拓的 VOA 推导见论文。 |
| (A.2) | [realize_range and nullAt_iff_orthogonal](lean/Atlas28/State.lean#L41-L164) | The range result allows any word family. Orthogonality uses the radial entries and an antilinear map fixing the words. 第一槽线性，第二槽取共轭，对所有同权字测径向根。 |
| §6 | [shift_word_mem](lean/Atlas28/Shift.lean#L33-L92), [wordSpan_finite](lean/Atlas28/WordFinite.lean#L42-L84) | Both shifts preserve length. In each weight the word set is finite and its spans are finite-dimensional and conjugation stable for a real family. 不要求字线性无关。 |
| (6.1) and (A.2) | [PlaneData](lean/Atlas28/Plane.lean#L34-L53), [RealVacuum.of_radial](lean/Atlas28/Bridge.lean#L77-L127) | Given a real vacuum realization and radial signs for all weights through step $p$, both word tests follow at $h,p$. 该条件推导未给出具体简单商上的全权径向符号。 |
| (2.6) | [SugawaraSum.quotient_contraction](lean/Atlas28/SugawaraSum.lean#L173-L190) | Given normal ordering on a vector, vanishing above its weight, a noncritical level and a current intertwiner, pairs both halves and descends the finite sum at any sufficiently high cutoff. 仍需给出实际真空模的零模公式。 |
| (3.2)–(3.5) | [Socle.gap_of_rank_bound](lean/Atlas28/Height.lean#L66-L161) | Inversion estimate, degree bound and strict gap for nonzero vectors given the rank bound on a finite-dimensional slot. 具体分次商的维数上界来自上游，不能从字的组合估计反推。 |
| (4.2)–(4.4) | [Square.contraction and square_identity](lean/Atlas28/Square.lean#L145-L246) | Assumes [local mode relations](lean/Atlas28/Square.lean#L99-L112), adjoint data and, for the inequality, nonnegative scalar weights and nonnegative squared lengths of the $F_{iu}v$ at lower weights. 使用实部及可加权的对偶基归一化。具体仿射投影的实例化仍属纸面论证。 |
| Lemma 5.1 | [exists_negative_lowest_real and exists_negative_lowest](lean/Atlas28/Lowest.lean#L237-L288) | Given the finite-dimensional form and horizontal hypotheses, selects a lowest vector. The integral version also needs even charges and the bracket. 此文件对第一槽反线性，按式 (2.4) 转换。 |
| §§4–5 | [Lowest.ProjectedCurrent.positive](lean/Atlas28/Projected.lean#L1059-L1074) | One finite-dimensional layer under [the full list of projected-current hypotheses](lean/Atlas28/Projected.lean#L900-L934). A projection onto the preceding step gives the lower component. Uses Chevalley colours with weights $1,1,1/2$. 须另给出投影、分离性、流关系、低权符号、奇异向量界与余核条件。 |
| Theorem 2.2, abstract induction | [CurrentData.all_weights](lean/Atlas28/Affine.lean#L951-L961) | All integer weights and all steps given [unprojected current data](lean/Atlas28/Affine.lean#L688-L714). 从抽象条件构造投影、推导限制非退化和逐层定号。具体简单商的条件仍须另行验证。 |
| (A.2), restricted range | [graded_unitary_through_one and graded_unitary_low_weight](lean/Atlas28/OneMoment.lean#L396-L452) | Both tests for all $Q\ge5$ in the evaluator when $p\le1$ or $h\le3$. 无须给定表示或径向正性。此处 $Q$ 的奇性可省略，论文的模型参数仍限定为奇数。 |

**Convention in the projected argument.** In `ProjectedCurrent`, the letter $U$ denotes one finite-dimensional layer $P_{p,h}$, with $h>0$, and $P$ projects to the preceding step. To compare with the paper at fixed $p$, take the ambient form $G_{\rm L}(x,y)=(-1)^p K(x,y)=(-1)^p S(y,x)$, linear in the second slot. This uses one constant sign on the ambient space. On the lower layer the paper instead switches sign, explaining the minus signs in `lower_pos` and `pair_nonneg`. The `socle` input is needed only on nonzero horizontal lowest-weight eigenvectors whose preserving parts all vanish. It supplies their charge and the strict gap. When every lowering part vanishes, `cokernel` asks only that $H_0x=0$. The paper proves the stronger vanishing of all horizontal modes.

固定层 $p$ 时，投影引理的环境型为 $(-1)^p K$，第二槽线性。论文中的 $G$ 则随层交替换号。低一层的正性在源码中相应地用环境型的负号表示。奇异符号的电荷和严格权重界、降层分量全零时 $H_0$ 的消失仍是该引理的假设。

**Abstract induction versus its application.** The [abstract theorem](lean/evidence/Affine.txt) constructs its projection through the current weight. It assumes no positive-weight layer signs. It requires the grading and filtration, the vacuum conditions, current identities and adjoints, and the filtration shifts. It also consumes the zero joint kernel at positive weight, Sugawara for all cutoffs above or equal to the input weight, the singular-symbol bound on lowest-weight representatives, and
$
H_0 R_{p+1,h}\ \subseteq\ R_{p,h}+\sum_{a,n>0}J^a_{-n} R_{p,h-n}.
$
It derives the cokernel condition from this inclusion. The [word argument](lean/Atlas28/Affine.lean#L643-L660) can give the analogous inclusion for all three zero modes under its own spanning and intertwining assumptions. These results do not identify an arbitrary current system with the required simple affine algebra.

全权归纳以真空的正性为起点。单层定理所需的投影以及低权定号由归纳给出。正权正模公共核、任意充分大截断的 Sugawara 恒等式、最低权代表的奇异符号界及上式仍需在实际对象上建立。论文中对应的证明见第 2–5 节。这里的 $a$ 遍历三个流标号，$n$ 遍历正整数。

The [29 declarations in the joint audit](lean/evidence/Audit.txt), [five projected-layer checks](lean/evidence/Projected.txt), [five induction checks](lean/evidence/Affine.txt), [five height checks](lean/evidence/Height.txt) and [four Sugawara checks](lean/evidence/SugawaraSum.txt) report only `propext`, `Classical.choice` and `Quot.sound`. These are records at the cited revisions. They are not a full problem audit.

**Outside this compiled subset.** The compiled abstract induction still needs a realization on the actual simple affine quotient. No supplied declaration completes the specialized coset transfer and the unrestricted word tests. The article's interpolation and signature applications are on paper. The [example calculation](script/example.py) is exact but finite. It is independent of Lean.

**未覆盖的范围。** 已编译模块没有把实际仿射简单商、全权归纳、陪集转移和无界字测试接成一个定理。没有把上游的部分结论、题面复核、有限算例或单模块编译计作 Comparator 对整题的接受。
