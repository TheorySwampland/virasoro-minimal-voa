# Quintic top-sector negativity and anchor reduction

**Status: complete top-sector estimate and polynomial reduction, not independently reviewed.** On the canonical Lee–Yang quintic cluster space, the highest matrix-degree-five Gaussian sector has the required negative sign throughout the continuous chamber \(c=-t<-4\). This is a strict all-weight estimate. It does not prove the full quintic layer: the lower Gaussian sectors and the harmful cubic Schur correction remain to be controlled.

## Top-sector theorem

Let \(H=D_1\), \(W=\operatorname{Sym}^2H\) with metric \(\frac12\operatorname{Tr}(ZZ^*)\), and let \(U=Z_1D_2\subset W\) be the isometric tangent image. Write \(J_5=\operatorname{Sym}^5Z_1\) for the top Gaussian feature map. For the canonical cluster symbols

\[
\mathcal K_5=\Delta(z_1,\ldots,z_5)^2\mathbb C[z_1,\ldots,z_5]^{\mathfrak S_5},
\]

the leading oscillator form \(g_5\) makes \(J_5\) isometric. Let \(D_5(c)\) be the Gaussian Gram operator on matrix degree five. Then, for every \(t>4\),

\[
\boxed{\quad
J_5^*D_5(-t)J_5\preceq
-t(t-2)(t-4)(t+1)(t+3)\,g_5
\quad\text{on }\mathcal K_5.\quad}
\tag{1}
\]

In particular, at \(t=22/5\) the strict negative constant is \(527472/3125\). The first nonzero quintic cluster weight is thirty, but (1) has no conformal-weight cutoff.

## Schur decomposition

In the symmetric-matrix normalization above,

\[
\operatorname{Sym}^5W=\bigoplus_{\mu\vdash5}\mathbb S_{2\mu}H,
\qquad
D_5(c)|_{\mathbb S_{2\mu}H}
=d_\mu(c):=\prod_{(i,j)\in\mu}(c+2j-i-1).
\]

This is the content-product formula in [the symmetric-matrix discussion](../../cluster-resummation/schur/README.md), rescaled to the \(\frac12\operatorname{Tr}\) metric. Put \(F_{ab}\) for the projection of matrix-pair factors \(a,b\) onto the fully symmetric four-current channel, and let \(\mathcal H_5=\sum_{a<b}F_{ab}\).

The transposition class sum \(\mathcal C_{10}\) on the ten current slots gives

\[
\mathcal H_5=\frac{\mathcal C_{10}+15I}{6}.
\]

Indeed each pair symmetrizer is one third of the identity plus one sixth of its four cross transpositions, while the five transpositions internal to matrix factors act trivially. The resulting eigenvalues and Gaussian factors are:

| \(\mu\) | \(\mathcal H_5\) | \(d_\mu(-t)\) |
| --- | --- | --- |
| \((5)\) | \(10\) | \(-t(t-2)(t-4)(t-6)(t-8)\) |
| \((4,1)\) | \(7\) | \(-t(t-2)(t-4)(t-6)(t+1)\) |
| \((3,2)\) | \(16/3\) | \(-t(t-2)(t-4)(t+1)(t-1)\) |
| \((3,1,1)\) | \(13/3\) | \(-t(t-2)(t-4)(t+1)(t+2)\) |
| \((2,2,1)\) | \(10/3\) | \(-t(t-2)(t+1)(t-1)(t+2)\) |
| \((2,1,1,1)\) | \(2\) | \(-t(t-2)(t+1)(t+2)(t+3)\) |
| \((1,1,1,1,1)\) | \(0\) | \(-t(t+1)(t+2)(t+3)(t+4)\) |

Let \(R=t(t-2)(t-4)(t+1)\). Comparing these seven eigenvalues proves the exact affine majorant

\[
D_5(-t)\preceq R\,[3\mathcal H_5-(t+15)I],\qquad t>4.
\tag{2}
\]

Equality holds on \((4,1),(3,2),(3,1,1)\). On the other four partitions, the right side minus the left side is respectively

\[
63t(t-2)(t-4),\quad
18t(t-2)(t+1),\quad
42t(t-2)(t+1),\quad
12t(t+1)(9t-8),
\]

all positive in the stated range.

## Cluster compression

For two tangent factors, the exact quadratic exterior-map singular value on pair weight \(\ell\) is

\[
\tau_\ell=4-\frac{288}{\ell(\ell-1)(\ell-3)(\ell+2)}.
\]

The cluster condition removes the \(\ell=4\) channel. On every surviving pair, \(\ell\ge6\), so \(\tau_\ell\ge\tau_6=18/5\). Since the quadratic exterior map has square \(6P_{22}\), the complementary four-current Cartan projection satisfies

\[
F_{ab}\preceq\frac25I
\]

as a quadratic-form inequality on the selected tangent pair. Summing over the ten pairs gives \(J_5^*\mathcal H_5J_5\preceq4g_5\) on \(\mathcal K_5\). Substitution into (2) proves (1).

At \(t=22/5\), the individual \((4,1)\) channel is positive and cannot simply be deleted. The estimate proves that its contribution is dominated collectively by the other channels after cluster compression. This is a quantitative compensation statement, not a channel-truncation claim.

## Three-anchor identity

Write the raw quintic Gram polynomial as

\[
H_5(c)=c^5I+c^4B+c^3C+c^2D+cE.
\]

For \(t\ge4\), put

\[
a_4=\frac{t(t-2)(t+1)}{40},\qquad
a_2=\frac{t(t-4)(t+1)}{12},\qquad
a_1=\frac{t(t-2)(t-4)}{15}.
\]

Interpolation at \(0,-4,-2,1\) gives

\[
\boxed{\quad
H_5(-t)=a_4H_5(-4)-a_2H_5(-2)-a_1H_5(1)
-R[(t+5)I-B].\quad}
\tag{3}
\]

The combination reproduces every coefficient of degrees one through three. Its residual on \(c^4\) is \(R\), and on \(c^5\) it is \(-R(t+5)\). These are exact matrix identities, with no commutativity assumption on the coefficient operators.

On \(\mathcal K_5\), the established pair-operator identification gives \(B\preceq10r_6I=29I/7\). Thus the last term of (3) is strictly negative in the Lee–Yang chamber. At \(t=22/5\), its magnitude is at least

\[
R\left(t+5-\frac{29}{7}\right)=\frac{2623104}{21875}.
\tag{4}
\]

## Joint cubic–quintic form

Use the fixed canonical cubic and quintic lifts before lower-layer elimination. The cubic Gram block has degree at most three in \(c\), and the cubic–quintic mixed block also has degree at most three (in full Bochner coordinates its maximum degree is two). Therefore (3) extends to the joint block \(\mathcal G_{3,5}(c)\), with residual only in the quintic diagonal:

\[
\mathcal G_{3,5}(-t)
=\Gamma_t-
\begin{pmatrix}0&0\\0&R[(t+5)I-B]\end{pmatrix},
\]

\[
\Gamma_t=a_4\mathcal G_{3,5}(-4)
-a_2\mathcal G_{3,5}(-2)-a_1\mathcal G_{3,5}(1).
\tag{5}
\]

The cubic diagonal of \(\Gamma_t\) is exactly the target cubic diagonal. The existing positive-charge comparison bounds that raw canonical cubic block by

\[
S_3(-t)\preceq
-t(t+1)\left(t-1-\frac{87}{70}\right)g_3<0.
\]

Consequently a uniform upper bound on the quintic Schur complement of \(\Gamma_t\), against its cubic block, strictly smaller than (4) would prove negativity of the joint form at the Lee–Yang charge. The already established positive and negative indices through degree four would then force the new quintic layer to be negative: the joint cubic–quintic space supplies all required negative directions, while the established lower filtration supplies all required positive directions. This is a sufficient mechanism, not a completed estimate.

## Remaining lower-sector obstruction

The three-anchor combination is not negative semidefinite on the ambient matrix feature space. On matrix degrees at most three it equals \(D_k(-t)\), so its two-matrix sector is positive. On matrix degree four its eigenvalues are

| \(\mu\vdash4\) | Combined anchor eigenvalue |
| --- | --- |
| \((4)\) | \(-7t(t-2)(t-4)\) |
| \((3,1)\) | \(0\) |
| \((2,2)\) | \(3t(t-2)(t+1)\) |
| \((2,1,1)\) | \(6t(t-2)(t+1)\) |
| \((1,1,1,1)\) | \(t(t+1)(11t-2)\) |

Thus the eight-current feature of a quintic jet, with three tangent factors and one quadratic normal factor, has positive ambient channels. The four-current features \(Z_1Z_4\) and \(Z_2Z_3\) also require control. The negative six- and two-current terms can compensate them, and favorable elimination of positive lower layers may help, but their separate norm bounds do not establish the required joint inequality. The cubic Schur subtraction is harmful for a desired negative quintic layer and must be included as in (5), or bounded by another explicit argument.

The exact algebraic identities and channel comparisons are reproduced by [algebra.py](algebra.py), with [saved output](algebra-output.txt). No finite-weight Gram scan is used in this note.

## Sign-only interpolation obstruction

Anchor signs alone cannot supply the missing quantitative estimate. The scalar polynomial

\[
H(c)=c^5-200c(c+4)(c-1)
\]

has leading coefficient one and \(B=0\le29/7\). It satisfies

\[
H(-4)=-1024,
\qquad H(-2)=-2432,
\qquad H(1)=1,
\]

but \(H(-22/5)=786368/3125>0\). Thus even favorable signs at both negative anchors, together with the positive anchor and pair bound, do not imply the desired quintic sign.

This remains a problem if positivity is required at every positive charge. A stronger scalar example is

\[
\widetilde H(c)=c(c+5)(c+21/5)((c-3)^2+1)
=c^5+\frac{16}{5}c^4-\frac{121}{5}c^3-34c^2+210c.
\]

It is strictly positive for all \(c>0\), has \(B=16/5<29/7\), and has negative values \(-40\) and \(-1716/5\) at \(-4\) and \(-2\), yet \(\widetilde H(-22/5)=92004/3125>0\).

These are counterexamples to an inference from the listed inequalities, not counterexamples to the Virasoro conjecture or realizations of its canonical cluster form. The top-sector theorem above supplies additional representation-theoretic information, but the lower-feature and joint-Schur estimates are still needed to exploit it.
