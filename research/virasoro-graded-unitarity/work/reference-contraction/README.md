# Reference contraction

Status: the actual minimal-model singular features can be removed by an exact Hilbert-space null-graph reduction. After lower-filtration elimination, the remaining positive Gaussian feature map is proved injective on the genuine quotient, with an explicit lower bound relative to the colored exterior metric. The desired stronger metric comparison becomes a well-defined contraction estimate. That final estimate is not proved here, and the all-degree graded-positivity proposition remains open.

## Comparison target

Write

\[
q=2m+3,\qquad a=-c_q/2,\qquad
\gamma=\frac am=3-\frac4q.
\]

The determinant exponent `a` and the tangent-matching scale `γ` are different. Let `Q_(m,p,h)` be the exact positive colored exterior form on the associated-graded quotient, and set

\[
R_{p,h}=\gamma^pQ_{m,p,h}.
\]

The proposed stronger statement is

\[
H_{q,p,h}\succeq R_{p,h},
\tag{1}
\]

where `H` is the actual parity-corrected Schur metric. Since `R` is positive definite on the true quotient, (1) would prove the required sign and nondegeneracy inductively in length.

The [pair comparison](../reference-comparison/pair.md) proves (1) for every model and every weight at length two; length one is equality. The new [exact comparison record](../reference-comparison/README.md) supplies higher-degree evidence and identifies a positive first connected comparison coefficient at every degree. Neither finite tests nor that leading coefficient bound the complete fixed-model remainder.

## Exact null-graph reduction

Fix a conformal weight and suppose only that the already treated lower-filtration quotient is nondegenerate. The Gaussian determinant gives a finite feature representation

\[
S(u,v)=\langle Tu,JTv\rangle
\]

with a positive ambient Hilbert norm and an involution `J`. The current corrected layer uses `J_p=(-1)^pJ`. Let

\[
N=T(\operatorname{Rad}S\cap G_p).
\]

This is a totally isotropic feature subspace, orthogonal to the entire Virasoro feature image at this weight. If `N_±` are its projections to the positive and negative eigenspaces of `J_p`, then `N` is the graph of an onto isometry `V:N_+→N_-`. Consequently, for any feature `x` orthogonal to `N`, its components in `N_+` and `N_-` have equal Gram contributions. Removing both by ordinary Hilbert orthogonal projection preserves the indefinite form and kills exactly the singular features.

This is a cancellation of the actual singular-vector graph; it is not deletion of a set of ambient Schur labels. The latter was already excluded by the [surviving Cartan channel](../cluster-resummation/schur/README.md).

After this reduction, choose a nondegenerate complement to the lower-filtration null space and remove it with its Krein orthogonal projection. The resulting maps on the genuine length-graded quotient satisfy

\[
\boxed{\qquad H=F_+^*F_+-F_-^*F_-.\qquad}
\tag{2}
\]

They are independent of changes of the lift by lower or null vectors. Their construction does not assume positivity or nondegeneracy of the current layer. In particular, it never inverts the singular universal lower Gram block. The [feature note](feature/README.md) gives the finite-dimensional construction and proves these claims.

## Positive features are already injective

The exact exterior reference is supported on symmetric-matrix partitions `μ` with first row `μ_1≤m`. Its positive coefficient on such a partition is

\[
c_\mu(m)=\prod_{(i,j)\in\mu}
\left(m+\frac{i-1}{2}-(j-1)\right)>0.
\]

Every other partition has a zero coefficient in the integer reference. At the actual exponent `a=mγ>m`, all these same channels remain positive. Their tangent degree-`p` features jointly have kernel exactly the leading ideal `I_m`, because that is the radical of the exterior reference.

Every actual singular feature from `G_p` has zero top-degree component in these reference channels: its top symbol lies in `I_m`, or it has shorter length. Hence `N_+` is orthogonal to their entire top-degree subspace. The Hilbert null-graph projection leaves those components unchanged. Lower-filtration elimination also leaves them unchanged, since every lower feature has matrix degree below `p`.

Thus `F_+` is injective on the genuine quotient before any sign conclusion about `H`. More quantitatively, put

\[
\kappa_{m,p}=\frac{(2a)_p}{\gamma^p(2m)_p}>0.
\]

Then

\[
\boxed{\qquad B:=F_+^*F_+\succeq\kappa_{m,p}R.\qquad}
\tag{3}
\]

For the coefficient comparison, a box of content `b=(i-1)/2-(j-1)` contributes the ratio `(a+b)/(γ(m+b))`, which decreases with `b`. The `k`th box in row order has `b≤(k-1)/2`. Multiplying the resulting bounds shows that the vertical partition `(1^p)` minimizes the actual-to-scaled-reference coefficient ratio, yielding exactly `κ_(m,p)`. Summing these positive channel inequalities proves (3).

This lower bound is uniform in conformal weight. Equivalently,

\[
B\succeq\frac{(2a)_p}{(2m)_p}Q_{m,p,h},
\qquad
\frac{(2a)_p}{(2m)_p}\sim
\frac{\Gamma(2m)}{\Gamma(2a)}p^{2(a-m)}
\quad(p\to\infty\text{ at fixed }q).
\]

It is not yet the desired comparison: `κ_(m,p)<1` for `p≥2`, and negative features remain. Its significance is that the positive feature Gram has an explicit nondegenerate reference before current-layer positivity is known.

## Precise contraction target

Choose the positive exterior factor `U` with `U*U=R` and set

\[
Y=\begin{pmatrix}F_-\\U\end{pmatrix}.
\]

The stronger comparison (1) is equivalent to

\[
Y=CF_+,\qquad \|C\|\le1.
\tag{4}
\]

By (3), the least-norm candidate is always well defined:

\[
C_0=YB^{-1}F_+^*,\qquad
\|C_0\|^2=
\left\|B^{-1/2}(F_-^*F_-+R)B^{-1/2}\right\|.
\tag{5}
\]

The missing estimate is that (5) is at most one. Douglas factorization proves the equivalence; it does not supply the bound. A non-strict contraction suffices because `R>0` already forces current-layer positivity.

A weaker sufficient condition for the original graded-positivity problem is also explicit. If

\[
F_-^*F_-\preceq\theta\kappa_{m,p}R
\quad\text{for some }\theta<1,
\]

then (3) gives `H≥(1-θ)κ_(m,p)R>0`. No such all-degree bound on the reduced negative map is proved here.

There is a legitimate variational operation available for that negative map. Before the Hilbert null projection, let `X_0` be the feature residual after removing a nondegenerate lower complement. Then

\[
\|F_-e\|^2=
\inf_{n\in N}\|P_-(X_0e-n)\|^2.
\tag{6}
\]

This is ordinary Hilbert distance to the negative projection of the actual singular subspace. Thus singular-ideal representatives may be optimized before estimating the negative sector. It differs from treating the indefinite lower-filtration Schur complement as a minimum, which is invalid.

## Limit of simpler comparisons

Several tempting shortcuts fail for exact reasons documented in the feature note.

* Krein orthogonal projections can have arbitrarily large Hilbert norm. Same-parity lower layers subtract positive terms in the corrected Schur formula, so positive lower references do not imply a conditional-variance inequality.
* Fractionally powering `det(I+PP*)^m` to exponent `a` does not preserve the quotient. On the `y_2` curve it gives `(1+y_2 bar(w_2))^a`, assigning a nonzero coefficient to the null top symbol `E_2^(m+1)` and negative coefficients at later degrees.
* Positive channels cannot be compared at fixed labels. On the vertical channel the desired reference-to-actual ratio is `γ^p(2m)_p/(2a)_p>1` for every `p≥2`. For fixed `m` it grows like a power of `p` times `γ^p`. Other channels must supply the compensation even where the final comparison is known to hold.
* A uniform strict contraction gap in (4) is unavailable. Length one is equality. At length two the exact relative correction tends to zero as the Casimir tends to infinity; in the scalar tower comparison the norm of the least contraction therefore approaches one.

The last point does not obstruct the non-strict estimate `||C_0||≤1`. It rules out replacing it by a weight-independent bound `||C_0||≤1-ε` with fixed positive `ε`.

## Remaining mechanism

The new reduction isolates actual null cancellation and provides a uniform-in-weight positive feature anchor. To complete a fixed-model proof, one must use the full singular ideal to control either the operator in (5) or the Hilbert quotient norm in (6). The exact reference radical and positivity alone do not do this. The known positive first connected comparison coefficient suggests estimating the remaining connected terms relative to that decaying pair operator, rather than discarding signs or asking for absolute closeness to the oscillator metric.

There is a precise conditional large-length criterion. Put

\[
\delta_q=2(a-m)=\frac{2(q-3)(q-2)}q\ge\frac{12}{5}>2.
\]

The elementary bounds `log(1+u)≥u/(1+u)` and a decreasing-sum integral give

\[
\log\frac{(2a)_p}{(2m)_p}
\ge\delta_q\sum_{j=0}^{p-1}\frac1{2a+j}
\ge\delta_q\log\left(1+\frac p{2a}\right).
\]

Thus `B≥(1+p/(2a))^(δ_q)Q`. If one could prove, for the null-reduced negative features in the inductive construction,

\[
F_-^*F_-\preceq C_q(1+p)^sQ_{m,p,h},
\qquad s<\delta_q,
\]

uniformly in weight, then every sufficiently large length would have the correct sign. For example, when `p≥max(2a,1)`, it suffices that `p^(δ_q-s)>C_q2^s(2a)^(δ_q)`. This would reduce the fixed-model problem to finitely many initial lengths. In particular a quadratic-growth negative-feature estimate would suffice for every allowed `q`. This is a conditional target for quotient-adapted connected-term estimates; no such bound is established by the existing raw normal-map majorants or by this note.

No all-degree comparison theorem or counterexample is asserted by this record. No old finite comparison or positivity certificate was rerun.
