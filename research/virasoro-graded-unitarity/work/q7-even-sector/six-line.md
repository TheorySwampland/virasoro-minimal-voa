# Six-fermion bound on the raw double-pair line

For every even excitation \(N\ge22\), the normalized raw symmetric double-pair vector \(v_N\) satisfies

\[
\|v_{N,[6]}\|^2
\le\frac{144}{7}+\frac{14688}{35}R_N
<\frac{129672}{6125}<22,
\qquad
R_N=\frac{197568000H_{N+1}}{\prod_{j=4}^{11}(N+j)}.
\tag{1}
\]

Here the norm on the six-fermion sector is its positive absolute norm, and the source has unit oscillator norm. This improves the estimate that treats all six pair insertions independently. It is a bound on the raw line before removing the triple-ground component; it does not by itself prove the quartic sign or bound the coupling to the clustered double-pair kernel. The argument is pending independent review.

## Source and normalization

Let \(U=D_2\) be the stress-symbol space, and let \(u_N\in U^{\otimes4}\) be the unit quasiprimary in the matching \(D_4^{(12)}\otimes D_4^{(34)}\), at total excitation \(N\). It is symmetric within each ground pair and, since \(N\) is even, under exchange of the two pairs. Put

\[
m_N=\langle u_N,(23)u_N\rangle,
\qquad
d_N=\|P_{\rm sym}u_N\|^2=\frac{1+2m_N}{3},
\qquad
v_N=\frac{P_{\rm sym}u_N}{\sqrt{d_N}}.
\]

The [exact matching-overlap formula](../q7-even-recoupling/line/README.md) gives \(m_N\ge0\). Symmetrization averages the three matchings, whose pairwise overlaps are all \(m_N\), proving the formula for \(d_N\).

Use the pair-space metric \(\frac12\operatorname{Tr}\), so the tangent map is isometric and the quadratic normal map \(L_2:\operatorname{Sym}^2U\to U^\perp\) has square \(\eta(C)\). Thus its coherent polynomial is \(Z_2(x)=L_2(x^{\otimes2})/\sqrt2\). The [sector calculation](../fermion-anchor/sector-bound.md) gives

\[
\eta_4=\frac{12}{5},\qquad \eta_6=\frac3{14},
\qquad \|E_3\|^2=24,
\]

where \(E_3\) is the Gaussian map from three pair-space particles to six fermions.

## Pair insertion

For each unordered pair \(ij\), apply \(L_2\) to those two source factors, symmetrize the remaining two tangent factors, and embed their tensor product isometrically in the occupation sector with two tangent particles and one normal particle. Follow this by \(E_3\), and denote the resulting map by \(G_{ij}\). The extension of the quartic six-fermion map to the labeled tensor power is

\[
\mathcal F=\frac1{\sqrt6}\sum_{i<j}G_{ij}.
\tag{2}
\]

It is invariant under permutations of the four source slots. The coefficient \(1/\sqrt6\) is fixed by the ordinary symmetric-tensor convention: on a symmetric source all six summands agree, and the precursor has squared norm \(6\langle\eta(C_{12})\rangle\), equivalently kernel \(A^2Q_2/2\). The occupation embedding includes the factor from placing the normal particle; no further factor of three is introduced.

The two insertions into the matching's own pairs vanish:

\[
G_{12}u_N=G_{34}u_N=0.
\tag{3}
\]

Indeed, the remaining tangent pair lies in its ground \(D_4\) channel, where its four-fermion exterior map is zero. Its squared channel coefficient is \(\tau_4=4-288/(4\cdot3\cdot1\cdot6)=0\). Global equivariance makes this vanish on the full ground-pair tower, including its descendants. Wedge multiplication by the normal pair cannot change zero into a nonzero vector.

The four cross-pair summands in (2) agree on \(u_N\), by its within-pair symmetries. If

\[
e_N=\langle u_N,\widetilde\eta(C_{13})u_N\rangle,
\]

where \(\widetilde\eta\) equals \(\eta\) on even relative channels and zero on odd channels, the operator bound for \(E_3\) gives \(\|G_{13}u_N\|^2\le24e_N\). Consequently

\[
\|\mathcal Fv_N\|^2
=\frac1{6d_N}\|4G_{13}u_N\|^2
\le\frac{64e_N}{d_N}
=\frac{192e_N}{1+2m_N}.
\tag{4}
\]

## Even cross-pair mass

The labeled matching vector need not be symmetric under the cross-pair swap \((13)\). Its total even relative-channel mass on that pair is exactly

\[
\left\langle u_N,\frac{I+(13)}2u_N\right\rangle
=\frac{1+m_N}{2}.
\]

Here \(\langle u_N,(13)u_N\rangle=m_N\), since conjugation by \((12)\), which fixes \(u_N\), carries \((23)\) to \((13)\). The cross-pair ground probability is

\[
\nu_N=\langle u_N,P_{13}u_N\rangle
=\|P_{12}(23)u_N\|^2\le R_N.
\]

This is the endpoint second moment proved in the [line calculation](../q7-even-recoupling/line/README.md). Monotonicity of the even-channel eigenvalues now gives

\[
e_N\le\frac3{28}(1+m_N)
+\left(\frac{12}{5}-\frac3{14}\right)\nu_N
=\frac3{28}(1+m_N)+\frac{153}{70}\nu_N.
\tag{5}
\]

Using \(m_N\ge0\) in (4)–(5) proves the first inequality of (1). The already established endpoint bound \(R_N<1/700\) for \(N\ge22\) proves the remaining inequalities. No new finite-weight calculation is used.

## Scope

The canonical line in the actual \(q=7\) cluster space is the projection of this raw matching line away from the triple-ground direction. Individual auxiliary fermion sectors need not be invariant under that projection. Any use of (1) for the simple quotient must therefore retain the chosen raw representative in the full comparison, or separately control the projection correction. In particular, this note does not replace the required line-to-kernel Schur estimate.
