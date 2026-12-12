# Proof map

**Theorem 1.1 is a paper candidate for the full problem.** The companion Lean project contains restricted theorems and conditional steps. It does not contain a Comparator-accepted proof of Theorem 1.1.

## Statement

Theoretical Physics Research Atlas problem 28 (corrected parity, revision `a722fedb`) uses $q$ for the **target**. The paper writes it as $Q$. The outward-facing tests use the [unchanged word definitions](lean/ResearchAtlas/Atlas0028VirasoroGradedUnitarity/Definition.lean), with $Q$ again named $q$ in that file. The first test is inclusion of radicals in (A.2), the second is the strict sign implication. The two statement reviews apply to the formulation alone.

| Position | Identification in the paper |
| --- | --- |
| [§1](../en/tex/problem.tex), (1.1)–(1.4) | $Q$ odd, $Q\ge5$, $h,p\ge0$, $d=0$, $\rho^2=1$, normalized vacuum, $z-w=\mathrm{i}$ |
| [§2](../en/tex/affine.tex), (2.1)–(2.7) | $t=(Q-5)/2$, $m=t+1$, $q=2m+1=Q-2$, $k=-2+2/q$, $\kappa=-3-2/q$ |
| [§6](../en/tex/plane.tex), (6.1) | $S(a,b)=\beta(a,\rho b)$, $K(a,b)=\beta(\rho a,b)=S(b,a)$, $B_h(a,b)=\sum_s S(L_1^s a,L_1^s b)/(s!)^2$ |
| [A](../en/tex/word.tex), (A.1)–(A.2) | $u_i\mapsto -2-u_i$, weight $\sum_i(2+u_i)$, strict earlier-step support $\ell(u)<p$. |

## Mathematical input

The [Popov–Rastelli article](https://arxiv.org/abs/2611.06616v5) and [LeanVOA v1.1](https://github.com/Fedor-Popov/Lean_VOA/tree/faedf8eb9e3fe275d3ac09e645aac694e496e965) are distinct citations. All links below use revision **faedf8eb9e3fe275d3ac09e645aac694e496e965**. The descriptions are based on the published statements and their hypotheses. No fresh replay of that library is claimed.

### Theorem 2.1

* [Final transfer](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesGenIncl.lean#L299-L306) and the [dictionary in Chapter L29](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/Notes/Textbook/chapters/L29.tex#L2759-L2816) give `VOA.TwoSeries.JetPoincareTwo.twoSeries_gradedUnitary_of_affine_final` with argument $t$. Its outstanding input is $h_A$, graded unitarity of the actual simple affine quotient for [this flag, form and compact conjugation](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesAffine.lean#L34-L108). The conclusion concerns every step on the simple Virasoro quotient with [the partition real structure](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesAffine.lean#L163-L165).
* [Layer and positivity definitions](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Core/GradedUnitarity.lean#L464-L558) specify bilinear orthogonality and sesquilinear positivity. Stability of the steps under $\rho$ and (2.4) identify both conventions. [Independent Virasoro result through length two](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/VirasoroLengthTwoLayerPositive.lean#L743-L758) takes index $m+1$ for the target charge. It concerns the radial flag.

### Lemma 3.1

The assertion about the actual quotient is a **composition**. Some early file comments record an earlier open status. The companion [Chapter L29](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/Notes/Textbook/chapters/L29.tex#L2967-L2987) explains the later dependencies.

1. [The quotient and currents](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesKoszulGr.lean#L34-L88) identify the degree-$p$ quotient and the induced nonnegative modes. The [singular space](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesSocleDualCore.lean#L44-L53) uses $f_0$ and charge $-2j$. It counts lowest-weight vectors.
2. [Slice theorem](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesArakawaUnconditional.lean#L505-L511) with [slice detection](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesDSSlice.lean#L359-L365) at $t=m-1$ gives detection on the base point of the symbol model. The [cyclicity argument](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesStrictWords.lean#L278-L287) and [character comparison](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesModelCharEndpoint.lean#L97-L111) give the [strict linear injection](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesStrictEndpoint.lean#L309-L345) used in (3.3). This uses properties of $M(2,2m+1)$, prior to the final transfer to $M(2,2m+3)$.
3. The [arrangement inclusion](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesGenIncl.lean#L282-L290) supplies the hypothesis of the [restricted degree range](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesArrangementSym.lean#L225-L229). The [reduction using the zeroth jet](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesPoincareZero.lean#L260-L269) and [remaining degree cases](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesHighDegSucc.lean#L433-L446) imply [model membership](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesHighEndpoint.lean#L102-L106), hence [the model bound](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesModelSocleEndpoint.lean#L229-L240).
4. Restrict the injection to the lowest-weight singular space. The [pullback](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesSpectrumModel.lean#L88-L97) gives the [rank inequality](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesSocleDual.lean#L145-L154) for the actual quotient. [The label and degree](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesInvariantsSocle.lean#L278-L300) give (3.2). No claim of equality is needed.

### Theorem 2.2

The [current-system nondegeneracy argument](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/AffineSl2BelowCriticalNoWall.lean#L290-L301) is used in Lemma 4.1. The proof presented here then truncates at the induction weight, contracts the mixed commutator in the **full rectangle** in (4.4), and obtains the sum of squares (4.3). The lower-weight inner product selects a negative lowest-weight vector if one exists. The two implications in (5.4) exclude the two zero-component cases without dividing by the Casimir gap. These are the steps that supply the affine hypothesis in the manuscript.

## Local formalization

See the [compilation record](lean/evidence/compilation.tsv), [direct theorem types](lean/evidence/OneMoment.txt) and [reproduction entry](lean/README.md). A compiled theorem with hypotheses establishes an implication. It cannot supply the hypotheses to itself.

| Paper | Compiled statement | Precise scope |
| --- | --- | --- |
| (A.1), (6.1) | [VacuumData.matrixElement_eq and planeEntry_eq](lean/Atlas28/Moment.lean#L131-L204) | The recursive vacuum evaluator agrees with a normalized bilinear vacuum realization, including arbitrary mode insertions. |
| (A.2) | [realize_range and nullAt_iff_orthogonal](lean/Atlas28/State.lean#L41-L164) | The range result allows any word family. Orthogonality uses the radial entries and an antilinear map fixing the words. |
| §6 | [shift_word_mem](lean/Atlas28/Shift.lean#L33-L92), [wordSpan_finite](lean/Atlas28/WordFinite.lean#L42-L84) | Both shifts preserve length. In each weight the word set is finite and its spans are finite-dimensional and conjugation stable for a real family. |
| (6.1) and (A.2) | [PlaneData](lean/Atlas28/Plane.lean#L34-L53), [RealVacuum.of_radial](lean/Atlas28/Bridge.lean#L77-L127) | Given a real vacuum realization and radial signs for all weights through step $p$, both word tests follow at $h,p$. |
| (2.6) | [SugawaraSum.quotient_contraction](lean/Atlas28/SugawaraSum.lean#L173-L190) | Given normal ordering on a vector, vanishing above its weight, a noncritical level and a current intertwiner, pairs both halves and descends the finite sum at any sufficiently high cutoff. |
| (3.2)–(3.5) | [Socle.gap_of_rank_bound](lean/Atlas28/Height.lean#L66-L161) | Inversion estimate, degree bound and strict gap for nonzero vectors given the rank bound on a finite-dimensional slot. |
| (4.2)–(4.4) | [Square.contraction and square_identity](lean/Atlas28/Square.lean#L145-L246) | Assumes [local mode relations](lean/Atlas28/Square.lean#L99-L112), adjoint data and, for the inequality, nonnegative scalar weights and nonnegative squared lengths of the $F_{iu}v$ at lower weights. |
| Lemma 5.1 | [exists_negative_lowest_real and exists_negative_lowest](lean/Atlas28/Lowest.lean#L237-L288) | Given the finite-dimensional form and horizontal hypotheses, selects a lowest vector. The integral version also needs even charges and the bracket. |
| §§4–5 | [Lowest.ProjectedCurrent.positive](lean/Atlas28/Projected.lean#L1059-L1074) | One finite-dimensional layer under [the full list of projected-current hypotheses](lean/Atlas28/Projected.lean#L900-L934). A projection onto the preceding step gives the lower component. Uses Chevalley colours with weights $1,1,1/2$. |
| Theorem 2.2, abstract induction | [CurrentData.all_weights](lean/Atlas28/Affine.lean#L951-L961) | All integer weights and all steps given [unprojected current data](lean/Atlas28/Affine.lean#L688-L714). |
| (A.2), restricted range | [graded_unitary_through_one and graded_unitary_low_weight](lean/Atlas28/OneMoment.lean#L396-L452) | Both tests for all $Q\ge5$ in the evaluator when $p\le1$ or $h\le3$. |

**Convention in the projected argument.** In `ProjectedCurrent`, the letter $U$ denotes one finite-dimensional layer $P_{p,h}$, with $h>0$, and $P$ projects to the preceding step. To compare with the paper at fixed $p$, take the ambient form $G_{\rm L}(x,y)=(-1)^p K(x,y)=(-1)^p S(y,x)$, linear in the second slot. This uses one constant sign on the ambient space. On the lower layer the paper instead switches sign, explaining the minus signs in `lower_pos` and `pair_nonneg`. The `socle` input is needed only on nonzero horizontal lowest-weight eigenvectors whose preserving parts all vanish. It supplies their charge and the strict gap. When every lowering part vanishes, `cokernel` asks only that $H_0x=0$. The paper proves the stronger vanishing of all horizontal modes.

**Abstract induction versus its application.** The [abstract theorem](lean/evidence/Affine.txt) constructs its projection through the current weight. It assumes no positive-weight layer signs. It requires the grading and filtration, the vacuum conditions, current identities and adjoints, and the filtration shifts. It also consumes the zero joint kernel at positive weight, Sugawara for all cutoffs above or equal to the input weight, the singular-symbol bound on lowest-weight representatives, and
$
H_0 R_{p+1,h}\ \subseteq\ R_{p,h}+\sum_{a,n>0}J^a_{-n} R_{p,h-n}.
$
It derives the cokernel condition from this inclusion. The [word argument](lean/Atlas28/Affine.lean#L643-L660) can give the analogous inclusion for all three zero modes under its own spanning and intertwining assumptions. These results do not identify an arbitrary current system with the required simple affine algebra.

The [29 declarations in the joint audit](lean/evidence/Audit.txt), [five projected-layer checks](lean/evidence/Projected.txt), [five induction checks](lean/evidence/Affine.txt), [five height checks](lean/evidence/Height.txt) and [four Sugawara checks](lean/evidence/SugawaraSum.txt) report only `propext`, `Classical.choice` and `Quot.sound`. These are records at the cited revisions. They are not a full problem audit.

**Outside this compiled subset.** The compiled abstract induction still needs a realization on the actual simple affine quotient. No supplied declaration completes the specialized coset transfer and the unrestricted word tests. The article's interpolation and signature applications are on paper. The [example calculation](script/example.py) is exact but finite. It is independent of Lean.
