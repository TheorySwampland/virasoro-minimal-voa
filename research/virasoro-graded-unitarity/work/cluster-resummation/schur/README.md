# Surviving negative Cartan channel

Status: a structural obstruction is proved. At the first degree where the parity-corrected determinant expansion has a negative highest-row channel, its compression to every nonzero FNO symbol subspace is nonzero; in fact that individual summand is negative definite on the symbol subspace. Lower-filtration corrections cannot remove it. This does not disprove positivity of the full Schur-complement metric, because the other channels can compensate. It rules out a quotient construction that merely deletes all negative Schur channels.

## Symmetric-matrix expansion

Use the exact [fermion Gaussian map](../../fermion-anchor/kernel.md)

\[
K_c(y,\overline w)=\det(I-Z(y)Z(w)^*)^{-c/2},\qquad Z=Z^{\mathsf T},
\]

and write \(\alpha=-c/2>0\), so the determinant is raised to the positive power \(\alpha\). Everything below can be interpreted in a finite matrix truncation large enough for a fixed conformal weight.

There are two related expansions whose representation labels must not be confused. For a general square matrix \(X\), dual Cauchy gives

\[
\det(I-X)^\alpha
=\sum_\lambda(-1)^{|\lambda|}
s_{\lambda'}(1^\alpha)s_\lambda(X),
\qquad
s_{\lambda'}(1^\alpha)=
\prod_{(i,j)\in\lambda}\frac{\alpha+i-j}{h_\lambda(i,j)}.
\]

For nonintegral \(\alpha\), this is polynomial continuation of the coefficient at every fixed degree. But the Gaussian matrices here are symmetric. Their irreducible polynomial decomposition is

\[
\operatorname{Sym}^k(\operatorname{Sym}^2\mathcal H)
=\bigoplus_{\mu\vdash k}S_{2\mu}\mathcal H.
\]

The corresponding symmetric-matrix binomial formula is

\[
\det(I-ZW^*)^\alpha
=\sum_\mu(-\alpha)_\mu\,\mathcal K_\mu(Z,W),
\]

\[
(-\alpha)_\mu
=\prod_{i\ge1}\left(-\alpha-\frac{i-1}{2}\right)_{\mu_i},
\tag{1}
\]

where \(\mathcal K_\mu\) is the positive Fischer–Fock kernel of \(S_{2\mu}\mathcal H\). These are the type-III symmetric-matrix parameters in the Faraut–Korányi formula; a primary research statement of the general formula and generalized Pochhammer convention is [Misra–Upmeier, §3, Eq. (3.22)](https://arxiv.org/abs/1507.08636).

After multiplying a homogeneous matrix degree \(k\) by its degree parity, the channel coefficient becomes

\[
(-1)^k(-\alpha)_\mu
=\prod_{(i,j)\in\mu}
\left(\alpha+\frac{i-1}{2}-(j-1)\right).
\tag{2}
\]

Thus treating the ordinary Schur coefficients in the first display as the irreducible symmetric-matrix coefficients would miss the half-step in (2). The obstruction below can also be proved directly on rank-one matrices, independently of the full binomial formula.

## Highest-row coefficient

The partition \(\mu=(p)\) is the Cartan summand \(\operatorname{Sym}^{2p}\mathcal H\). Restrict to rank-one symmetric matrices \(Z=xx^{\mathsf T}\), \(W=yy^{\mathsf T}\). Then

\[
\det(I-tZW^*)^\alpha
=(1-t\langle x,y\rangle^2)^\alpha.
\]

All other summands vanish on rank-one matrices. Hence the parity-corrected degree-\(p\) Cartan kernel has coefficient

\[
\binom\alpha p\langle x,y\rangle^{2p}.
\tag{3}
\]

Equivalently, relative to the Cartan Fischer kernel, its coefficient is the falling product \(\alpha(\alpha-1)\cdots(\alpha-p+1)\).

If \(\alpha\notin\mathbb Z\) and

\[
p_0=\lfloor\alpha\rfloor+2,
\]

then this coefficient is negative. At this first bad degree every other partition has \(\mu_1\le p_0-1\), so every factor in (2) is positive. The Cartan summand is therefore the only negative top-matrix-degree channel at that degree.

For the two charges requested in this task:

| Model | \(\alpha=-c/2\) | First bad degree | Cartan coefficient in (3) |
| --- | --- | --- | --- |
| \((2,5)\) | \(11/5\) | 4 | \(-11/625\) |
| \((2,7)\) | \(34/7\) | 6 | \(-1989/117649\) |

These are content-product identities, not finite-weight tests.

## Injectivity of the Cartan projection

The tangent matrices of the Gaussian map are

\[
(P_n)_{ij}=-\sqrt{ij}\,\delta_{i+j,n},\qquad n\ge2.
\]

Complete symmetrization

\[
\operatorname{Sym}^p(\operatorname{Sym}^2\mathcal H)
\longrightarrow\operatorname{Sym}^{2p}\mathcal H
\]

is the Cartan projection, up to the harmless positive normalization of symmetric tensors. In commuting coordinates \(x_i\), it sends a tangent generator to the quadratic polynomial

\[
E_n\longmapsto-B_n(x),\qquad
B_n(x)=\sum_{i+j=n}\sqrt{ij}\,x_ix_j.
\tag{4}
\]

The crucial fact is that the entire polynomial algebra map (4) is injective. Put \(a_i=\sqrt i\,x_i\). For any finite mode cutoff \(M\),

\[
B_2=a_1^2,\qquad
B_n=2a_1a_{n-1}+\sum_{i=2}^{n-2}a_ia_{n-i},\quad 3\le n\le M.
\]

On the open set \(a_1\ne0\), one can prescribe arbitrary \(B_3,\ldots,B_M\) and solve successively for \(a_2,\ldots,a_{M-1}\). Varying \(a_1\ne0\) also varies \(B_2\) over all nonzero complex values. Therefore a polynomial relation among \(B_2,\ldots,B_M\) would vanish on a dense open set and must be zero. Equivalently, their Jacobian determinant is \((2a_1)^{M-1}\ne0\).

It follows that

\[
\boxed{\quad
\text{every nonzero homogeneous Virasoro top symbol has a nonzero Cartan component.}
\quad}
\tag{5}
\]

This statement is stronger than needed for clustering. The Gaussian identification of a canonical dual polynomial with a top symbol is an invertible diagonal identification at each finite weight. Hence (5) applies to every nonzero vector in

\[
\Delta(z)^2\operatorname{Sym}_p
\]

for Yang–Lee, and to any other nonzero FNO surviving symbol subspace. No particular presentation of the \((2,7)\) clustering ideal is required for the argument.

At \(p=p_0\), let \(\Phi_{\mathrm C}\) denote this Cartan map on the chosen cluster subspace. Then its individual contribution to the parity-corrected form is

\[
-\left|\alpha(\alpha-1)\cdots(\alpha-p_0+1)\right|
\Phi_{\mathrm C}^*\Phi_{\mathrm C}.
\]

Because \(\Phi_{\mathrm C}\) is injective, this summand is negative definite on every finite-dimensional nonzero cluster subspace. In particular, clustering does not annihilate the first bad partition channel, even partially by passing to a nontrivial kernel of this map.

## Lower-filtration corrections cannot remove it

The full map has \(Z(y)=P(y)+O(y^2)\). A degree-\(p\) Virasoro jet has matrix-polynomial features of degrees \(k\le p\). Its top matrix degree \(k=p\) comes exclusively from \(P(y)^{\otimes p}\); nonlinear terms in \(Z\) first affect lower matrix degree. A vector of Virasoro length less than \(p\) has no matrix-degree-\(p\) component at all.

Consequently the Cartan component in (5) is unchanged by adding arbitrary lower-filtration corrections, including the corrections used to form a Shapovalov orthogonal layer. It also cannot be killed by changing a representative of a nonzero associated-graded quotient class: a representative with zero Cartan top component would have zero top symbol by injectivity and hence represent a lower-filtration class.

This conclusion is separate from the earlier [pure-fermion-sector obstruction](../../fermion-anchor/kernel.md). That obstruction detected an unavoidable lower-particle piece. The present obstruction detects an unavoidable negative irreducible channel inside the highest matrix degree itself, at the nonintegral minimal-model charge.

## Minimal-model nulls are not Schur truncations

For every odd \(q\ge5\),

\[
2\alpha_q=-c_q=3q-13+\frac{12}{q}
\]

is not an integer, since such a \(q\) does not divide twelve. Thus \(\alpha_q\) is not a half-integer. Every possible zero of a factor in (2) is a half-integer, so none of the ambient symmetric-matrix coefficients vanish at any of these minimal-model charges.

Nevertheless the Virasoro vacuum form has its known singular radical. Therefore the radical cannot arise by omitting zero-weight ambient Schur channels. A nonzero singular vector maps to a nonzero feature vector, whose norm and pairing with the Virasoro image vanish through cancellation between nonzero channel contributions. The ambient Schur form is nondegenerate weight by weight, while its restriction to the Virasoro feature image can have a radical.

At integral \(\alpha\), some determinant channels really do vanish, which is useful for fermion anchors. Analytic continuation to the minimal-model values does not preserve that truncation mechanism. Half-integral parameters can also have special zeros in some rows, but the highest-row falling product still has negative nonzero coefficients whenever \(\alpha\) is not an integer. No general channelwise positivity statement at all half-integral parameters is used here.

## Required resummation

At the first bad degree, the top matrix-degree form has the exact structural shape

\[
Q_{\mathrm{top}}
=\sum_{\mu\ne(p_0)}c_\mu\Phi_\mu^*\Phi_\mu
-|c_{(p_0)}|\Phi_{\mathrm C}^*\Phi_{\mathrm C},
\qquad c_\mu>0.
\]

A viable proof can therefore seek a quantitative domination inequality for the Cartan map by the other channels; it cannot replace that inequality by \(\Phi_{\mathrm C}=0\). The full length-layer problem additionally contains the lower matrix-degree feature maps and the lower-filtration Schur subtraction.

More generally collect the feature maps with positive and negative coefficients into \(T_+\) and \(T_-\), absorbing their positive coefficient magnitudes. The corrected form is then a difference of positive Gram forms,

\[
T_+^*T_+-T_-^*T_-.
\]

A quotient-adapted resummation must identify the minimal radical inside this feature image and establish a strict contraction of the surviving negative part relative to the positive part. This is a concrete formulation of the needed interchannel inequality. Its positive and negative maps cannot be replaced by a subset of partition labels, because the unavoidable Cartan channel survives every nonzero top symbol. No such contraction estimate is proved in this batch, and the original graded-positivity conjecture remains unaffected by this obstruction alone.
