# Canonical quintic mechanism

**Status: an all-weight top-sector theorem and an exact next-layer reduction are proved, pending independent review. Full degree-five positivity remains open.** The canonical Lee–Yang quintic space begins at weight thirty. Its entire highest matrix-degree contribution is uniformly negative, even though one irreducible Gaussian channel has the wrong sign. The unresolved part is a quantitative comparison of lower Gaussian features and the cubic Schur correction.

## Canonical setting

Use the real, charge-independent Bochner sections and fixed cluster spaces from [the canonical chamber](../cluster-chamber/canonical/README.md):

\[
\mathcal K_r=\Delta(z_1,\ldots,z_r)^2
\mathbb C[z_1,\ldots,z_r]^{\mathfrak S_r},\qquad r\ge2.
\]

At \(c=-22/5\), these sections identify the prescribed simple-quotient filtration. Through degree four, their restrictions are nondegenerate with alternating signs at every weight, and continuously for every \(c\le-22/5\). All spaces below are these canonical sections; the literal admissible-PBW chamber, already refuted, is not used.

Global-conformal equivariance reduces the problem to quasiprimary blocks. At a quintic weight \(h\ge30\), the relevant retained lower quasiprimary layers have degrees two, three, and four. Their signs are respectively positive, negative, and positive. Eliminating the cubic block therefore creates a positive correction when the desired quintic sign is negative; raw quintic negativity alone would not prove the result.

## Exact coherent expansion

Write \(K_c=\exp(cF)\), \(F_{11}=A\), and \(F_{1j}=F_{j1}=0\) for \(j\ge2\), as in [the cumulant construction](../triple-form/cumulant.md). Coefficient extraction gives

\[
\begin{aligned}
H_5(c)={}&\frac{c^5}{120}A^5
+\frac{c^4}{6}A^3F_{22}
+\frac{c^3}{2}\bigl(A^2F_{33}+AF_{22}^2\bigr)\\
&+c^2\bigl(AF_{44}+F_{22}F_{33}+F_{23}F_{32}\bigr)
+cF_{55}.
\end{aligned}
\]

The mixed kernels needed for lower-layer elimination are

\[
S_c(U_2,U_5)=cF_{25},\qquad
S_c(U_3,U_5)=c^2AF_{24}+cF_{35},
\]

\[
S_c(U_4,U_5)=\frac{c^3}{2}A^2F_{23}
+c^2(AF_{34}+F_{22}F_{23})+cF_{45}.
\]

Relative to \(g_5=A^5/120\), the \(c^4\) coefficient is the pair sum

\[
B_5=\sum_{i<j}r(C_{ij})\preceq10r_6I=\frac{29}{7}I
\]

on \(\mathcal K_5\).

## Top-sector theorem

The [Schur-channel argument](anchor/README.md) proves, for every \(t>4\),

\[
\boxed{\quad
J_5^*D_5(-t)J_5
\preceq-t(t-2)(t-4)(t+1)(t+3)g_5.
\quad}
\]

Here \(J_5\) is the tangent feature map into matrix degree five and \(D_5\) is its Gaussian Gram operator. The proof compares all seven irreducible Schur channels to an affine function of the sum of four-current Cartan pair projections. The hard-core condition bounds each such projection by \(2/5\), giving the required compensation between channels.

At the Lee–Yang charge the negative constant is \(527472/3125\). The estimate holds at every conformal weight. It does not require the unfavorable \((4,1)\) channel to vanish and is compatible with the previously proved injectivity obstruction to deleting bad channels.

## Joint anchor target

For \(t\ge4\), set

\[
a_4=\frac{t(t-2)(t+1)}{40},\quad
a_2=\frac{t(t-4)(t+1)}{12},\quad
a_1=\frac{t(t-2)(t-4)}{15},\quad
R=t(t-2)(t-4)(t+1).
\]

Let \(\mathcal G_{3,5}(c)\) be the joint raw canonical cubic–quintic Gram block. Since its cubic and mixed blocks have charge degree at most three, interpolation gives

\[
\mathcal G_{3,5}(-t)
=\Gamma_t-
\begin{pmatrix}0&0\\0&R[(t+5)I-B_5]\end{pmatrix},
\]

\[
\Gamma_t=a_4\mathcal G_{3,5}(-4)
-a_2\mathcal G_{3,5}(-2)-a_1\mathcal G_{3,5}(1).
\]

The cubic diagonal of \(\Gamma_t\) is exactly the target negative cubic block. A concrete sufficient next step is therefore:

\[
\boxed{\quad
\operatorname{Schur}_3\Gamma_{22/5}
\prec\frac{2623104}{21875}I
\quad\text{uniformly in quasiprimary weight}.\quad}
\]

This would make the joint cubic–quintic form negative definite. Together with the positive directions already established through degree four, its negative index would force the entire new quintic layer to be negative and nondegenerate. This index argument includes the harmful cubic Schur correction rather than discarding it.

## Relevant lower features

The homogeneous degree-five coefficient in the formal Gaussian exponential has the following matrix-degree pieces, written in ordinary commuting-product notation:

| Matrix degree | Quintic precursor |
| --- | --- |
| 1 | \(Z_5\) |
| 2 | \(Z_1Z_4+Z_2Z_3\) |
| 3 | \((Z_1^2Z_3+Z_1Z_2^2)/2\) |
| 4 | \(Z_1^3Z_2/6\) |
| 5 | \(Z_1^5/120\) |

The anchored operators use the corresponding Fock normalizations. For \(t>4\), matrix degrees one and three have negative Gaussian forms. In particular the unknown \(Z_5\) map enters a negative two-current Gram form jointly with the cubic \(Z_3\) map; it need not be bounded to obtain an upper bound on that joint contribution.

The positive terms that need comparison are the four-current features \(Z_1Z_4+Z_2Z_3\) and the positive part of the eight-current feature \(Z_1^3Z_2\). The available separate normal-map bounds do not control them sharply enough. Positive quartic elimination, a relative bound against the negative features, or optimization over genuine minimal-model null vectors may help. None of those required inequalities is proved in this batch.

## Exact obstruction to sign-only iteration

The anchor note supplies scalar countermodels showing that favorable signs at \(-4,-2,1\), positivity at every positive charge, and the bound \(B_5\le29/7\) do not by themselves imply quintic negativity at \(-22/5\). One example is

\[
H(c)=c(c+5)(c+21/5)((c-3)^2+1),
\]

which has leading coefficients \(c^5+(16/5)c^4\), negative values at both negative anchors, and positive values for every \(c>0\), but \(H(-22/5)=92004/3125>0\).

This is an obstruction to the proposed inference from those inequalities, not a Virasoro realization or a counterexample to graded positivity. The new top-sector theorem adds genuine representation-theoretic control, while the lower-feature and joint-Schur estimate remains the next substantive task.
