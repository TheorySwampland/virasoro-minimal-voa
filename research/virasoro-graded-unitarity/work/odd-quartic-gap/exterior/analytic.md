# Combined six-particle bound

Status: analytic all-weight bound, not independently reviewed. Keeping the positive six-current sector of the `c=1` anchor improves the effective negative six-fermion constant from `24` to `18+10/(t+1)` in the quartic comparison at `c=-t`. Combined with the odd pair-projector bound, this closes the odd-quasiprimary quartic case `q=9`.

## Pair space and normalization

Let \(H=D_1\) be the positive current one-particle space and \(W=\operatorname{Sym}^2H\), with symmetric-matrix metric \(\frac12\operatorname{Tr}(ZZ^*)\). The tangent subspace is \(U=Z_1D_2\), and the quadratic normal map \(Z_2\) takes values in \(N=U^\perp\). The quartic six-particle precursor lies in the bosonic occupation sector

\[
\psi\in\operatorname{Sym}^2U\otimes N\subset\operatorname{Sym}^3W.
\]

All symmetric powers here carry the bosonic Fock metric. This is the same precursor and normalization as in [the sector bound](../../fermion-anchor/sector-bound.md).

The Gaussian fermion and boson maps from \(\operatorname{Sym}^3W\) will be denoted \(E_3\) and \(B_3\), respectively. Their target sectors have three creators of each fermion flavor, or six creators of the ordinary boson. Write \(P_6,P_{42},P_{222}\) for the mutually orthogonal Schur projections in

\[
\operatorname{Sym}^3(\operatorname{Sym}^2H)
=\mathbb S_{(6)}H\oplus\mathbb S_{(4,2)}H\oplus\mathbb S_{(2,2,2)}H.
\]

The established determinant normalization gives

\[
E_3^*E_3=24P_{222}.
\]

The bosonic Gaussian \(\exp(\frac12\sum Z_{ij}a_i^*a_j^*)\Omega\) gives

\[
B_3^*B_3=15P_6.
\]

To check the latter constant, use a one-dimensional current space and its unit vector in \(W\), represented by \(Z=\sqrt2\). The domain cubic has Fock norm squared \(3!=6\). Its image is \((a^*)^6/(2\sqrt2)\), of squared norm \(6!/8=90\); the ratio is \(15\). Unitary-group equivariance and multiplicity one then determine the operator on the whole Schur summand. These statements can first be made in a finite current-mode truncation large enough for the chosen weight, so no infinite-dimensional spectral assumption is needed.

## A four-current projection inequality

For each pair of the three \(W\) factors, let \(F_{ab}\) project the corresponding four current factors onto their fully symmetric subspace \(\mathbb S_{(4)}H\). Put

\[
\mathcal A=F_{12}+F_{13}+F_{23}.
\]

Then

\[
\mathcal A=3P_6+\frac43P_{42}.
\tag{1}
\]

One direct derivation uses the class sum \(\mathcal C\) of the fifteen transpositions of six current slots. Each of the three transpositions internal to a \(W\) factor acts as the identity. For two \(W\) factors, the fully symmetric four-current projection equals one third of the identity plus one sixth of the sum of the four cross transpositions, after compression to the pair-symmetric space. Summing over the three pairs gives \(\mathcal A=(\mathcal C+3I)/6\). The transposition class sum acts on the three Young shapes by the sums of their box contents, respectively \(15,5,-3\), proving (1).

On two tangent factors,

\[
F_{12}|_{\operatorname{Sym}^2U}\succeq\frac13I.
\tag{2}
\]

Indeed the quadratic exterior map has square \(6P_{22}\) on \(\operatorname{Sym}^2W=\mathbb S_{(4)}H\oplus\mathbb S_{(2,2)}H\). On the tangent pair channel of lowest weight \(\ell\), its squared singular value is

\[
\tau_\ell
=4-2r_\ell+2\eta_\ell
=4-\frac{288}{\ell(\ell-1)(\ell-3)(\ell+2)}
\le4.
\]

This follows from the quadratic `c=-2` Gram form and its two-fermion contribution, using the exact \(r_\ell,\eta_\ell\) from the existing length-two and sector calculations. Consequently \(P_{22}\preceq\frac23I\) on \(\operatorname{Sym}^2U\), proving (2).

For \(\psi\) in the occupation sector with exactly two tangent factors and one normal factor,

\[
\langle\psi,\mathcal A\psi\rangle\ge\frac13\|\psi\|^2.
\tag{3}
\]

For example, under the split of factors `12|3`, the `UU|N` component has squared norm \(\|\psi\|^2/3\) by symmetry. It is orthogonal, even after applying \(F_{12}\), to the remaining `UN|U` component because their spectator factors lie in \(N\) and \(U\). On the first component apply (2); on the other component use positivity of \(F_{12}\). This gives \(\langle F_{12}\rangle\ge\|\psi\|^2/9\). Summing the three choices proves (3). The spectator orthogonality is essential; no unproved block-diagonality of \(F_{12}\) on its own two slots is assumed.

## Combined anchor inequality

For \(0\le d\le30\), equations (1) and (3) imply

\[
\begin{aligned}
24P_{222}-dP_6
&=24I-\frac{24+d}{3}\mathcal A
-\frac{120-4d}{9}P_{42}\\
&\preceq\frac{192-d}{9}I
\end{aligned}
\tag{4}
\]

as a quadratic-form inequality on \(\operatorname{Sym}^2U\otimes N\). This does not assert an unweighted exterior norm bound of `18`; the retained positive bosonic sector is needed.

In the quartic comparison write

\[
a=\frac{t(t+1)}6,\qquad b=\frac{t(t-2)}3,\qquad t\ge2.
\]

At odd quasiprimary weight, the two-fermion component is zero. The negative contribution from the `c=-2` anchor is therefore bounded by \(-a\|E_3\psi\|^2\). Retain the positive six-boson contribution \(b\|B_3\psi\|^2\) from the `c=1` anchor and discard its other positive sectors, together with the positive fermionic sectors. Set

\[
d=15b/a=\frac{30(t-2)}{t+1}<30.
\]

Equation (4) then gives

\[
aH_4(-2)+bH_4(1)
\succeq-a\left(18+\frac{10}{t+1}\right)\|\psi\|^2.
\tag{5}
\]

The same formal symmetric matrix \(Z\) realizes both anchors, so their six-particle precursor is identical. Its kernel is \(A^2Q_2/2\), and the established insertion estimate is

\[
\|\psi(v)\|^2
\le\left\langle v,\sum_{i<j}\eta(C_{ij})v\right\rangle.
\]

Thus the improved quartic lower bound is

\[
H_4(-t)\succeq a\left[
6(t-2)\bigl((t+1)I-\mathcal R_4\bigr)
-\left(18+\frac{10}{t+1}\right)\sum_{i<j}\eta(C_{ij})
\right]
\tag{6}
\]

on the odd quasiprimary symbol space.

## Parameter nine

For odd total quasiprimary weight, the product of two disjoint lowest-pair projectors vanishes. Indeed its symmetric image lies in \(\operatorname{Sym}^2D_4\), whose quasiprimary weights are even. Summing the three disjoint matchings therefore gives \(\sum P_{ij}\preceq3I\). Using the pair eigenvalues

\[
r_4=\frac{22}5,\quad r_6=\frac{29}{70},\qquad
\eta_4=\frac{12}5,\quad\eta_6=\frac3{14},
\]

and monotonicity above the ground pair channel yields

\[
\mathcal R_4\preceq\frac{1011}{70}I,
\qquad\sum_{i<j}\eta(C_{ij})\preceq\frac{549}{70}I.
\]

At \(q=9\), \(t=46/3\), so

\[
6(t-2)\left(t+1-\frac{1011}{70}\right)
=\frac{3176}{21},\qquad
18+\frac{10}{t+1}=\frac{912}{49}.
\]

The margin in (6) is strictly positive:

\[
\frac{3176}{21}-\frac{912}{49}\frac{549}{70}
=\frac{27088}{5145}>0.
\]

Consequently the raw quartic form is positive on every odd quasiprimary symbol at this charge. At odd weight the quadratic quasiprimary is absent, and eliminating the negative cubic layer only increases the form. The existing quotient argument therefore gives the required positive quartic orthogonal layer at every odd quasiprimary weight for `q=9`.

For `q=7`, this estimate alone is insufficient on the known triple-ground-free pair bound. It would suffice to prove the stronger odd-space estimate \(\sum P_{ij}\preceq14I/9\) there; that sharper recoupling statement is not proved in this note.
