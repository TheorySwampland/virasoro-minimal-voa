# Yang Lee null mode redundancy and quasiprimary compression

The higher modes of the weight-four Yang Lee null field do not add an independent operator relation once the full Virasoro relations and the null zero mode hold. On quasiprimaries, the zero-mode energy identity admits a useful compression to the single map \(L_2\), with an explicit positive multiplier on each global conformal tower. This reduces the unresolved sign question to a weighted contraction bound.

## All null modes follow from the zero mode

At \(c=-22/5\), put

\[
Q=L_{-2}^2\Omega-\frac35L_{-4}\Omega,
\qquad
Y(Q,z)=\sum_{m\in\mathbb Z}Q_mz^{-m-4}.
\]

The Virasoro commutators give

\[
L_1Q=0,\qquad
L_2Q=(c+22/5)T=0,\qquad
L_3Q=L_4Q=0.
\]

All higher positive modes vanish by weight. Thus \(Q\) is a Virasoro primary of weight four in the universal vacuum module at this central charge. Its modes satisfy

\[
[L_n,Q_m]=(3n-m)Q_{n+m}.
\tag{1}
\]

In particular,

\[
Q_n=\frac1{3n}[L_n,Q_0],\qquad n\ne0.
\tag{2}
\]

Consequently the full operator identity \(Q_0=0\), together with the Virasoro representation, implies every \(Q_n=0\). Modes of derivatives of \(Q\) are scalar multiples of its modes, and modes of normally ordered products involving \(Q\) are sums of products involving its modes. They therefore vanish as well. The null ideal supplies no further independent global relation through these operations.

At a finite induction cutoff, a negative mode in (2) can involve an energy identity at a higher weight. It can therefore express compatibility with future weights; this observation does not make it an independent relation on a completed representation.

## Explicit positive modes

Normal ordering gives

\[
Q_0=L_0^2+\frac15L_0+
2\sum_{n\ge1}L_{-n}L_n,
\tag{3}
\]

and, for \(m\ge1\),

\[
Q_m=
2\sum_{n\ge1}L_{-n}L_{m+n}
+\sum_{j=1}^{m-1}L_{m-j}L_j
+\left(2L_0+\frac{-3m^2+5m+2}{10}\right)L_m.
\tag{4}
\]

For example,

\[
Q_2=2\sum_{n\ge1}L_{-n}L_{n+2}
+L_1^2+2L_0L_2.
\]

These identities are finite on any fixed vector. Equation (4) can also be recovered from (2), so treating its quadratic expression as new sign information would double-count the zero-mode relation.

## Compression on a quasiprimary

Let \(v\in V_h\cap\ker L_1\), with \(h\ge4\), and write \(w=L_2v\). Since

\[
[L_1,L_n]=(1-n)L_{n+1},
\]

one has

\[
L_{s+2}v=\frac{(-1)^s}{s!}L_1^sw,\qquad s\ge0.
\tag{5}
\]

Decompose \(w\) into the global conformal towers at weight \(h-2\):

\[
w=\sum_k w_k,\qquad
w_k\in L_{-1}^{\,r_k}(\ker L_1\cap V_k),
\qquad r_k=h-2-k.
\]

Distinct base weights are orthogonal for the Shapovalov form \(S\). For a tower vector \(w_k=L_{-1}^{r}u_k\), the \(\mathfrak{sl}_2\) relations imply

\[
S(L_1^sw_k,L_1^sw_k)
=\frac{r!}{(r-s)!}(2k+r-s)_s\,S(w_k,w_k)
\qquad(0\le s\le r).
\]

Therefore Vandermonde's identity gives

\[
\begin{aligned}
\sum_{n\ge2}S(L_nv,L_nv)
&=\sum_k
\left[
\sum_{s=0}^{r_k}
\binom{r_k}{s}\binom{2k+r_k-1}{s}
\right]S(w_k,w_k)\\
&=\sum_k
\binom{2h-5}{h-2-k}S(w_k,w_k).
\end{aligned}
\tag{6}
\]

Let \(J_h\) act on the tower with base weight \(k\) by

\[
J_h|_k=\binom{2h-5}{h-2-k}>0.
\tag{7}
\]

Then the null-field energy identity on quasiprimaries is exactly

\[
S(v,v)
=-\frac{2}{h(h+1/5)}
S(L_2v,J_hL_2v).
\tag{8}
\]

The construction of \(J_h\) depends only on the global conformal representation and preserves each length layer. In particular it is positive for every already-positive corrected lower-weight layer metric.

## Remaining contraction bound

Assume the lower-weight corrected layer forms are positive, and the weight-\(h\) filtration has been split nondegenerately. On the quasiprimary part of \(W_{p,h}\), decompose

\[
L_2=A_2+C_2,
\qquad
A_2:W_{p,h}\to W_{p,h-2},\quad
C_2:W_{p,h}\to W_{p-1,h-2}.
\]

Equation (8) becomes

\[
H_{p,h}(v,v)
=\frac{2}{h(h+1/5)}
\left(
\|C_2v\|_{J_hH_{p-1,h-2}}^2
-\|A_2v\|_{J_hH_{p,h-2}}^2
\right).
\tag{9}
\]

The map \(C_2\) on this quasiprimary subspace is injective. Indeed its signed adjoint is the projected creation map \(P_h\pi_{p,h}L_{-2}\), which is surjective by the [single-creation reduction](../energy/spectral-reduction.md). Thus, on \(\operatorname{im}C_2\), define

\[
F_{p,h}=A_2(C_2|_{\ker L_1\cap W_{p,h}})^{-1}.
\]

The desired positive sign on the quasiprimary layer is equivalent to

\[
\|F_{p,h}u\|_{J_hH_{p,h-2}}
<
\|u\|_{J_hH_{p-1,h-2}}
\qquad (u\ne0).
\tag{10}
\]

This is a finite-dimensional strict contraction statement with an explicit tower weight. The map \(A_2\) is fixed by the associated-graded action, but \(C_2\) contains the unknown current-layer metric through adjointness, so the reformulation alone is not a constructive positivity test. No proof of (10) for arbitrary \(p,h\) has been obtained. Equations (1)–(4) show why additional modes of the same null field cannot, by themselves, supply an independent identity selecting the positive branch; one needs a quantitative inequality or a constructive realization of this contraction.
