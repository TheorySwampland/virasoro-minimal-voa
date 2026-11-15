# Perverse displacement and the PBW flag

**Status: exact degree-four geometry and a concrete failure of direct flag transport, pending independent review.** The displaced hyperbolic compact-image dimensions agree with the PBW dimensions at the first weight where two nonzero Virasoro lengths occur. Nevertheless, transporting the displacement cut by the direct fixed-point/AFLT basis identification does not give the prescribed PBW filtration. This rules out that particular identification. An integral or Rees construction before localization remains a different, unresolved possibility.

## First discriminating geometry

Use the rational cocharacter and conventions of the [specialized image construction](../geometric-polarization/README.md). A point of the rank-two Gieseker fixed locus with \(n_+\) positive tangent weights at instanton number \(d\) has hyperbolic shift

\[
\delta=4d-2n_+,
\qquad p_{\mathrm{hyp}}=\delta/2.
\]

The [complete degree-four fixed-locus calculation](fixed-example/README.md) proves that every positive-dimensional component has zero ordinary compact-to-usual cohomology image. In addition to affine lines, there is a component \(\mathbb P^1\times\mathbb A^1\), whose trivial affine factor kills that image. The remaining isolated-point distribution is

\[
5+4t+t^2\quad(q\ge7\text{ odd}),
\qquad
5+4t\quad(q=5),
\tag{1}
\]

where \(t\) records \(p_{\mathrm{hyp}}\). Removing the diagonal Heisenberg contributions by the semismall decomposition gives the \(SL_2\) distributions \(t+t^2\) and \(t\), respectively. These agree with the dimensions of the actual length layers. The disappearance at \(q=5\) occurs at its genuine weight-four null vector.

The isolated-point [enumeration](isolated.py) and [saved data](isolated.json) use the exact ADHM tangent character. They were used to locate the first test, not to infer vanishing of the nonproper components; the latter has a separate geometric proof in the linked note.

## Direct transport being tested

For \(q=7\) and \(q=9\), the unique isolated point with \(p_{\mathrm{hyp}}=2\) has geometric bipartition

\[
(Y_1,Y_2)=((2),(2)),
\qquad \operatorname{wt}V=\{0,2,2-q,4-q\}.
\tag{2}
\]

All other surviving points at weight four have \(p_{\mathrm{hyp}}\le1\). The direct proposal would therefore take their span and intersect it with the pure Virasoro factor \(V_q\otimes|0\rangle_H\). If it recovered PBW length, that intersection would be

\[
G_1V_{q,4}=\mathbb C L_{-4}\Omega.
\tag{3}
\]

We test this proposal using the orthogonal fixed-point/AFLT basis of the localized \(\mathrm{Vir}\otimes H\) representation. The AFLT source and its conventions are retained in the [earlier basis note](../cherednik/aflt/README.md). Its Appendix C gives the commuting integral \(I_3\) and its bipartition eigenvalues. This test uses a new weight-four vector and a new filtration question; it is not the earlier weight-two sign-operator test.

## Exact point vector

Put

\[
x=\frac2q,\qquad b=i\sqrt x,\qquad
Q=b+b^{-1},\qquad P=Q/2,
\]

and rescale the auxiliary Heisenberg modes by

\[
\beta_n=\sqrt{x}\,a_n,
\qquad [\beta_m,\beta_n]=\frac{x m}{2}\delta_{m,-n}.
\]

The real rational operator \(J=x^{3/2}I_3\) is

\[
\begin{aligned}
J={}&x\sum_{k\ne0}\beta_{-k}L_k
2(1-x)\sum_{k>0}k\beta_{-k}\beta_k\\
&+\sum_{m,n>0}
\left(\beta_{-m}\beta_{-n}\beta_{m+n}
+\beta_{-m-n}\beta_m\beta_n\right).
\end{aligned}
\tag{4}
\]

The geometric convention for rows and framings corresponds to AFLT labels \((Y_2^T,Y_1^T)\). One can check the conversion directly from eigenvalues: the AFLT eigenvalue of (4) is \(-x^2/2\) times the sum of the geometric tautological weights. Thus (2) corresponds to AFLT \(((1,1),(1,1))\) and eigenvalue

\[
\lambda=2x-4x^2.
\tag{5}
\]

At \(q=7\) and \(q=9\), (5) is a simple eigenvalue on the ten-dimensional weight-four vacuum tensor space. The exact computation constructs (4) from the Virasoro and Heisenberg commutators, verifies its adjointness against the tensor Gram form, and solves this one-dimensional eigenspace. Normalize its vector \(v_*\) so the coefficient of \(L_{-2}^2\Omega\) is one. In both cases its pure Virasoro component is

\[
\pi_{\mathrm{Vir}}v_*
=L_{-2}^2\Omega-L_{-4}\Omega.
\tag{6}
\]

The other terms contain positive-degree auxiliary oscillators and are orthogonal to the pure Virasoro factor. The resulting exact values are

| \(q\) | \(\lambda\) | \(S(v_*,v_*)\) | \(S(v_*,L_{-4}\Omega)\) |
| --- | --- | --- | --- |
| 7 | \(12/49\) | \(324/49\) | \(136/7\) |
| 9 | \(20/81\) | \(880/27\) | \(92/3\) |

Full matrices, eigenvectors, and coefficients are saved in [flag-test.json](flag-test.json); [flag_test.py](flag_test.py) reproduces only this discriminating calculation.

## Wrong embedded line

The fixed-point/AFLT basis is orthogonal and \(v_*\) has nonzero norm. Therefore the span of the other nine fixed-point vectors is exactly \(v_*^\perp\). Using (6) and the elementary vacuum Gram entries,

\[
S(v_*,L_{-4}\Omega)=3c_q-5c_q=-2c_q\ne0,
\tag{7}
\]

\[
S(v_*,L_{-2}^2\Omega)
=\frac{c_q(c_q+8)}2-3c_q
=\frac{c_q(c_q+2)}2.
\]

Consequently the direct displacement-at-most-one point span intersects the pure Virasoro factor in

\[
\boxed{\quad
\mathbb C\left(L_{-2}^2\Omega+\frac{c_q+2}{4}L_{-4}\Omega\right),
\quad q=7,9,
\quad}
\tag{8}
\]

which is different from (3). In particular the known length-one vector \(L_{-4}\Omega\) is not even in this proposed first filtered piece. A scalar renormalization of fixed-point vectors cannot change the span or remove (7).

Thus the degree distributions in (1) do not establish equality of the embedded filtrations. Taking absolute fixed-point norms would produce a positive form for this alternate flag; it would not prove positivity for the flag specified in the research problem.

Projecting the same nine-dimensional point span onto the Virasoro factor also fails. Let \(E=V_q\otimes H\), \(V=V_q\otimes|0\rangle_H\), and let \(\pi:E_4\to V_4\) be the tensor-orthogonal projection. If a vector \(w\in V_4\) annihilates \(\pi(v_*^\perp)\), it annihilates \(v_*^\perp\), hence lies in \(\mathbb Cv_*\). But \(v_*\) has nonzero auxiliary components, so \(V_4\cap\mathbb Cv_*=0\). Nondegeneracy of \(S|_{V_4}\) therefore implies

\[
\pi(v_*^\perp)=V_4.
\tag{9}
\]

The intersection construction gives the wrong one-dimensional line (8), while the projection construction gives the whole two-dimensional space. This exhibits the source-image versus target-intersection issue in the actual proposed flag, rather than only in an abstract filtered example.

## Integral distinction and continuation

This result concerns the direct localization map followed by the fixed-point/AFLT identification and intersection with the Virasoro factor. It does not refute every possible filtration on the intrinsic hyperbolic compact-image object. In particular, taking the \(SL_2\) intersection-complex summand, taking perverse truncations, retaining the equivariant lattice, and then specializing a degree-two parameter to one need not commute with this direct point-span operation.

The [correspondence analysis](correspondence/README.md) isolates the missing compatibility. The geometric Virasoro generators come from a commutator of a tautological Chern class with a diagonal Heisenberg correspondence. Their cohomological degrees alone do not bound the specialized displacement filtration: inverse equivariant Euler factors and the evaluation \(u=1\) erase the degrees that would be needed for that inference. A filtered commutator theorem would require a specific integral lattice and strict compatibility of these maps with its induced filtration.

A viable continuation must therefore construct that integral comparison and prove it sends the genuine length-one line (3) to the correct intrinsic filtered piece. The already-failed direct map cannot be used as that comparison. No new counterexample to the original graded-unitarity proposition is asserted.
