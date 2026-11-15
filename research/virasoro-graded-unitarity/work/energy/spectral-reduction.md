# Yang Lee layer operator and spectral reduction

This note isolates the operator equation supplied by the Yang Lee null field. It gives a unique positive candidate for each new layer metric once all lower-weight corrected metrics are positive, but the same equation admits negative spectral branches. The mixed Virasoro commutator adds an exact creation Gram identity; its remaining terms have no automatic sign.

## Length preserving action

Write \(E_{p,h}=(G_p/G_{p-1})_h\). In the associated graded algebra let \(x_m=[L_{-m}\Omega]\), \(m\ge2\). For \(n>0\), the action induced by \(L_n\) is

\[
A_n=\sum_{m\ge n+2}(m+n)x_{m-n}\frac{\partial}{\partial x_m}.
\tag{1}
\]

Any commutator term in which \(n-m\ge-1\) must move through another creation factor, or reach the vacuum, and therefore loses at least one factor. The translation action is \(A_{-1}x_m=(m-1)x_{m+1}\). These formulas descend through the homogeneous Yang Lee relations.

For the canonical dual polynomial coordinate

\[
f_\ell(z_1,\ldots,z_p)=
\sum_{m_1,\ldots,m_p\ge2}
\ell(x_{m_1}\cdots x_{m_p})
\prod_i z_i^{m_i-2},
\]

the transpose is

\[
A_n^\vee=\sum_{i=1}^p
\left(z_i^{n+1}\partial_{z_i}+2(n+1)z_i^n\right),
\qquad n\ge-1.
\tag{2}
\]

This is a transpose action, so its commutator has the opposite order from the state-space action. It preserves the Yang Lee ideal \(\mathcal I_p=\Delta(z)^2\operatorname{Sym}_p\). Dividing out the Vandermonde square gives

\[
\Delta^{-2}A_n^\vee\Delta^2
=\sum_i z_i^{n+1}\partial_i+
2(n+1)\sum_i z_i^n+
2\sum_{i<j}\frac{z_i^{n+1}-z_j^{n+1}}{z_i-z_j}.
\tag{3}
\]

For \(n=-1,0,1\), the three operators are respectively

\[
\sum_i\partial_i,\qquad
\sum_i z_i\partial_i+p(p+1),\qquad
\sum_i z_i^2\partial_i+2(p+1)\sum_i z_i.
\tag{4}
\]

This directly explains the first weight \(p(p+1)\) of the length-\(p\) layer and its global conformal structure. The operators \(A_{-n}\), \(n\ge2\), on the orthogonal layer are not furnished by (1): the original \(L_{-n}\) raises length, and its length-preserving projection depends on the Shapovalov form.

## Orthogonal operator decomposition

Assume the filtration restrictions have been proved nondegenerate through the weight under discussion, so the layers \(W_{p,h}\) are defined. Identify \(W_{p,h}\) with \(E_{p,h}\), and put

\[
H_{p,h}=(-1)^p S|_{W_{p,h}}.
\]

Positivity of \(H_{p,h}\) is the assertion to prove. For \(n>0\),

\[
L_n=A_n+C_n,\qquad L_{-n}=A_{-n}+E_n.
\tag{5}
\]

Here \(A_{\pm n}\) preserve length, \(C_n\) lowers it by one, and \(E_n\) raises it by one. The map \(E_n\) on associated graded is multiplication by \(x_n\), for \(n\ge2\). For \(n=1\), \(C_1=E_1=0\), since translation and its adjoint preserve each layer.

Use columns and the matrix convention \(\langle u,v\rangle_H=u^*Hv\). Contravariance gives

\[
A_{-n}=H_{p,h}^{-1}A_n^*H_{p,h-n},\qquad
C_n=-H_{p-1,h-n}^{-1}E_n^*H_{p,h}.
\tag{6}
\]

The minus sign in the second formula comes from the change in the corrected parity.

## Matrix equation from the null field

The [energy identity](../algebraic/energy-identity.md) is

\[
\sum_{n>0}L_{-n}L_n=-k_hI,\qquad
k_h=\frac12h\left(h+\frac15\right)>0.
\]

Its component preserving length, together with (6), gives

\[
H R H-k_hH-T=0,
\tag{7}
\]

where \(H=H_{p,h}\) and

\[
R=\sum_{n\ge2}E_nH_{p-1,h-n}^{-1}E_n^*,\qquad
T=\sum_{n\ge1}A_n^*H_{p,h-n}A_n.
\tag{8}
\]

Suppose all the corrected metrics on the right side are positive definite. Then \(T\ge0\), and \(R>0\): multiplication by the generators \(x_n\) spans \(E_{p,h}\), so the map \(\bigoplus_{n\ge2}E_{p-1,h-n}\to E_{p,h}\) is surjective.

Set \(X=R^{1/2}HR^{1/2}\), \(K=R^{1/2}TR^{1/2}\). Equation (7) becomes

\[
X^2-k_hX-K=0,\qquad K\ge0.
\tag{9}
\]

In particular \(X\) commutes with \(K\). On an eigenspace of \(K\) with eigenvalue \(t\ge0\), every eigenvalue of \(X\) is

\[
x_\pm(t)=\frac{k_h\pm\sqrt{k_h^2+4t}}2.
\tag{10}
\]

The positive solution is unique:

\[
H_+=R^{-1/2}
\frac{k_hI+\sqrt{k_h^2I+4K}}2R^{-1/2}.
\tag{11}
\]

For \(t>0\), however, the negative root is also nonzero and solves the same equation. On \(\ker K\), nondegeneracy excludes the zero root and forces the positive root \(k_h\). This proves positivity at a layer's first possible weight, conditional on the lower signs, because then \(A_n=0\) and \(T=0\). It does not select the positive branch at a later weight.

The length-changing components of the same null-field identity are

\[
\sum_{n>0}E_nA_n=0,\qquad
\sum_{n>0}A_{-n}C_n=0.
\tag{12}
\]

The first is the classical relation obtained from the arc ideal \(x(z)^2=0\), and the second is its adjoint. After substituting (6), the metric factors cancel. Thus (12) adds no spectral branch selection to (9).

## One creation mode suffices on quasiprimaries

Let \(P_h\) be the global \(\mathfrak{sl}_2\) projector onto \(\ker L_1\) at weight \(h\), and let \(\pi_{p,h}\) be the orthogonal projection onto \(W_{p,h}\), assuming the filtration restrictions are nondegenerate. Then

\[
P_h\pi_{p,h}L_{-2}:
W_{p-1,h-2}\longrightarrow
W_{p,h}\cap\ker L_1
\tag{12a}
\]

is surjective. This statement holds in any Virasoro vacuum quotient with the indicated nondegenerate splitting; it does not use the Yang Lee energy identity.

To prove it, write \(D=L_{-1}\). The identity

\[
L_{-n}=\frac{(\operatorname{ad}D)^{n-2}L_{-2}}{(n-2)!}
\]

implies, modulo vectors with an outer \(D\),

\[
L_{-n}v\equiv
\frac{(-1)^{n-2}}{(n-2)!}\,
L_{-2}D^{n-2}v.
\tag{12b}
\]

Translation preserves filtration degree. Every length-\(p\) creation word therefore lies, modulo translation and lower length, in the image of \(L_{-2}G_{p-1,h-2}\). The contribution from \(G_{p-2,h-2}\) is lower length, so one can replace the source by \(W_{p-1,h-2}\). Global projection identifies the translation quotient with quasiprimaries, proving (12a). Equivalently, on the dual polynomial space the map is restriction to the last variable zero; this is injective on translation-invariant polynomials, since translating all variables by minus the last variable recovers the full polynomial from that restriction.

Thus a sign induction can focus on the Gram form of the single projected creation map (12a). Its positivity remains to be proved. Even for a quasiprimary source \(u\) of weight \(k\), the projection before removing lower filtration gives

\[
P_{k+2}L_{-2}u
=L_{-2}u-\frac{3}{2(2k+1)}L_{-1}^2u,
\]

and

\[
S(P_{k+2}L_{-2}u,P_{k+2}L_{-2}u)
=\left(4k+\frac c2-\frac{9k}{2k+1}\right)S(u,u)
+S(L_2u,L_2u).
\tag{12c}
\]

The desired \(p\)-layer form additionally subtracts the norm of the projection into \(G_{p-1}\). In particular, the large-\(k\) sign of the coefficient in (12c) does not establish the required opposite sign of the new length layer.

## Mixed commutator

The length-preserving component of the Virasoro mixed commutator is

\[
[A_n,A_{-m}]+[C_n,E_m]
=(n+m)A_{n-m}+
\frac c{12}(n^3-n)\delta_{nm}I.
\tag{13}
\]

Here \(c=-22/5\). Let \(u\in E_{p-1,h-n}\) and \(v\in E_{p-1,h-m}\). Moving modes using the corrected adjoint convention gives the exact identity

\[
\begin{aligned}
H_{p,h}(E_nu,E_mv)
={}&H_{p-1,h}(A_{-n}u,A_{-m}v)\\
&-H_{p-1,h-n-m}(A_mu,A_nv)\\
&+H_{p-2,h-n-m}(C_mu,C_nv)\\
&-(n+m)H_{p-1,h-n}(u,A_{n-m}v)\\
&-\frac c{12}(n^3-n)\delta_{nm}H_{p-1,h-n}(u,v).
\end{aligned}
\tag{14}
\]

Zero weight spaces and nonexistent layers are interpreted as zero. Every term on the right uses a smaller filtration degree, although \(A_{-n}\) may reach the current weight \(h\). Thus (14) gives a creation Gram matrix from the lower-degree representations.

For \(p=1\), only the central term survives and immediately gives the negative central charge criterion. For general \(p\), sum (14) over \(n,m\) for a vector \(\sum_nE_nu_n\). The first term becomes the positive square \(\|\sum_nA_{-n}u_n\|^2\). The second and third terms are partial transposes of positive Gram arrays:

\[
\sum_{n,m}\langle V_{mn},V_{nm}\rangle
=\|V_{\mathrm{sym}}\|^2-\|V_{\mathrm{alt}}\|^2.
\tag{15}
\]

Consequently lower-degree positivity alone does not assign either sum a sign. When \(u_n=C_nw\), commutativity of the lowering operators removes the antisymmetric part of the \(C\)-array, but the \(A\)-array and the \(A_{n-m}\) term remain. An additional inequality controlling these terms, or a representation construction selecting (11), is still required.

## Speculative deformation direction

An anchor-and-continuity proof would need a continuous family that preserves the minimal quotient and the relevant filtration, since varying the Virasoro central charge destroys the Yang Lee null relation. A possible target is a deformed Virasoro family with the logarithmic deformation-parameter ratio fixed at the \((2,5)\) value. One would need an explicit endpoint metric with alternating length signs, identification of its limit with the present filtration, and an analogue of the null-field argument excluding degeneracy along the family. None of these requirements has been established here.

There is an immediate filtration difficulty: the deformed Virasoro exchange relation is quadratic. A positive mode can produce two negative modes when commuted past a negative mode, so preservation of the ordinary number-of-factors filtration is not automatic. Thus the undeformed proof cannot simply be transported along such a family.
