# Fixed locus at the boundary vacuum specialization

**Status: exact ADHM descriptions and a hyperbolic-restriction obstruction, pending independent review.** The one-parameter action producing \((c_q,h=0)\) has nonproper fixed components already at instanton number one. A second explicitly described affine line appears at instanton number \(q-1\). The fixed locus has a finite graded-quiver description in each instanton degree, and the ambient symplectic form restricts to zero on its tangent spaces. A finite cyclic intermediate fixed locus is symplectic. None of these facts identifies a polarized realization of the minimal Virasoro radical quotient.

## Convention

Put \(s=2-q<0\), and use rank-two ADHM data

\[
B_1,B_2\in\operatorname{End}V,\qquad
I:W\to V,\qquad J:V\to W,
\qquad [B_1,B_2]+IJ=0,
\]

where \(\dim V=d\), \(\dim W=2\), and stability means that \(I(W)\) generates \(V\) under \(B_1,B_2\). The torus action is

\[
(t_1,t_2,e)\cdot(B_1,B_2,I,J)
=(t_1B_1,t_2B_2,Ie^{-1},t_1t_2eJ).
\tag{1}
\]

This is the convention used in Nakajima–Yoshioka, [*Instanton counting on blowup. I*, arXiv:math/0306198](https://arxiv.org/pdf/math/0306198), in the ADHM description and tangent complex. Their rank-two, degree-one example also identifies the Gieseker space with \(\mathbb C^2\times T^*\mathbb P^1\).

Take

\[
\lambda(t)=(t^2,t^{-q},\operatorname{diag}(1,t^{q-2})).
\tag{2}
\]

The ordered framing difference is \(a_1-a_2=2-q=s\), agreeing with the specialization in the [geometric reformulation](../../geometric-hodge/README.md). A common shift of both framing weights is gauge-trivial. If an integral cocharacter of the simply connected framing torus is desired, double all weights; this changes neither the fixed locus nor the weight signs.

Choose the compensating gauge action so that the transformed datum in (1) equals \(g(t)\cdot(B_1,B_2,I,J)\), and write \(V=\bigoplus_nV_n\) for the weights of \(g\). It is convenient to use the negatives of the framing weights:

\[
W_0\cong\mathbb C,\qquad W_s\cong\mathbb C.
\]

The fixed equations become

\[
B_1:V_n\to V_{n+2},\qquad
B_2:V_n\to V_{n-q},\qquad
I:W_n\to V_n,\qquad
J:V_n\to W_{n+s}.
\tag{3}
\]

In particular the only possible \(J\)-arrows are \(V_0\to W_s\) and \(V_{-s}\to W_0\). The moment relation has degree \(s\), rather than degree zero.

## Finite graded-quiver model

For a fixed finite dimension vector \(v_n=\dim V_n\), equations (3), the degree-\(s\) moment relation, and stability give a quotient by \(\prod_n GL(V_n)\). These quotients give the \(\lambda\)-fixed Gieseker locus, separated by the discrete gauge-weight dimension vector.

Only finitely many vertices are relevant at fixed \(d\). Let \(F_\ell\) be the span of words of length at most \(\ell\) in \(B_1,B_2\) applied to \(I(W)\). If \(F_\ell=F_{\ell+1}\), stability forces \(F_\ell=V\). Consequently \(F_{d-1}=V\). Thus every nonzero \(V_n\) has

\[
n=\alpha+2a-qb,
\qquad \alpha\in\{0,s\},\quad a,b\ge0,\quad a+b\le d-1.
\tag{4}
\]

The interval \([s-q(d-1),2(d-1)]\) is therefore a finite sufficient vertex range.

The ADHM symplectic form has weight \(t^s\). Since \(s\ne0\), its restriction to the fixed tangent space vanishes. Thus the smooth fixed components are isotropic, and the degree-\(s\) relation in (3) cannot be read as the usual degree-zero preprojective relation of a symplectic fixed quiver variety.

## Degree one

There are two stable graded possibilities.

* For \(V=V_0\), choose \(I=(1,0)\), \(B_1=B_2=0\), and \(J=(0,z)^T\). The moment relation is automatic, and \(z\in\mathbb C\) is a free gauge-invariant coordinate. This component is \(\mathbb A^1\).
* For \(V=V_s\), only the second framing vector generates \(V\); there is no allowed \(J\)-arrow. This component is a point.

Therefore

\[
\mathfrak M(2,1)^\lambda\cong\mathbb A^1\sqcup\{\mathrm{pt}\}.
\tag{5}
\]

The Uhlenbeck affinization has coordinates \(x=B_1,y=B_2\) and the traceless rank-one meson

\[
M=JI=\begin{pmatrix}u&v\\z&-u\end{pmatrix},
\qquad u^2+vz=0.
\]

Its weights are

\[
\operatorname{wt}(x,y,u,v,z)=(2,-q,s,2s,0).
\tag{6}
\]

Hence the Uhlenbeck fixed locus is exactly \(\mathbb A^1_z\). The affine line in (5) maps isomorphically to it; the isolated point maps to \(z=0\). In particular neither the full Gieseker fixed locus nor the Uhlenbeck fixed locus is proper.

On the open fixed line \(z\ne0\), eliminate \(v=-u^2/z\). The tangent weights are

\[
(0,s,2,-q),
\tag{7}
\]

with one positive, two negative, and one zero weight.

For the convention \(\Phi_+=p_!j^*\) using the \(t\to0\) attracting set, the local constant intersection complex \(\mathbb Q[4]\) therefore goes to \(\mathbb Q_{\mathbb A^1}[2]\). With the opposite attraction it goes locally to \(\mathbb Q_{\mathbb A^1}[0]\). A perverse local system on the smooth curve instead has shift \([1]\). Thus neither unshifted convention is perverse-exact here.

In fact the positive-attraction calculation is global at this degree. The nilpotent cone is \(\mathbb C^2/\{\pm1\}\), hence rationally smooth over \(\mathbb Q\), so the Uhlenbeck intersection complex is constant with shift four. Its attracting set is \(\{y=u=v=0\}\cong\mathbb A^1_x\times\mathbb A^1_z\), giving \(\Phi_+IC=\mathbb Q_{\mathbb A^1_z}[2]\).

The ordinary compact-to-usual cohomology map of this affine line is zero: its compact cohomology occurs in degree two and its usual cohomology in degree zero. Thus that image discards this degree-one Uhlenbeck contribution, consistently with the algebraic vacuum relation \(L_{-1}\Omega=0\). This compatibility does not identify the geometric image with the complete Virasoro radical in other degrees.

## Degree two

Stability permits exactly five weight multisets:

\[
\{0,2\},\quad\{0,-q\},\quad
\{s,s+2\},\quad\{s,s-q\},\quad\{0,s\}.
\]

For the first two, the single nonzero \(B\)-arrow and \(I\)-arrow can be fixed to one, and \(J:V_0\to W_s\) is free. The next two have no allowed \(J\)-arrow. In the last case both \(I\)-arrows are nonzero and the moment relation forces \(J=0\). No additional arrow coincidences occur for odd \(q\ge5\). Consequently

\[
\mathfrak M(2,2)^\lambda
\cong\mathbb A^1\sqcup\mathbb A^1\sqcup3\{\mathrm{pt}\}.
\tag{8}
\]

Its ordinary compact-to-usual cohomology image has rank three, matching the level-two character of the vacuum Virasoro module times its auxiliary Heisenberg factor. A rank match does not identify the \(SL_2\) Uhlenbeck intersection-complex summand or the twisted pairing. In particular the separate [tangent calculation](../tangent.py) shows that the isolated component \(\{0,s\}\) is itself nonperverse after unshifted hyperbolic restriction. Compact support does not automatically eliminate every perversity defect.

## First opposite-framing component

Put \(r=q-2=-s\), an odd positive integer, and take \(d=r+1=q-1\). Define

\[
V=\bigoplus_{j=0}^{r}\mathbb Cv_j,
\qquad\operatorname{wt}(v_j)=-r+2j,
\]

\[
B_1v_j=v_{j+1}\ (j<r),\quad B_1v_r=0,
\quad B_2=0,
\quad I(W_s)=\mathbb Cv_0,
\quad I(W_0)=0,
\quad Jv_r=z\,W_0.
\tag{9}
\]

All other values of \(J\) vanish. Every \(V\)-weight is odd, so there are no possible \(B_2\)-arrows or degree-\(s\) relation terms. Stability forces the chain arrows to be nonzero and allows gauge normalization to (9). Thus this entire fixed component is another affine line \(\mathbb A^1_z\).

For \(z\ne0\), the datum is also costable: every nonzero \(B_1\)-invariant subspace contains the last chain vector, on which \(J\ne0\). Hence the nonzero line lies in the regular Uhlenbeck locus. Its nonconstant meson coordinate is

\[
J B_1^{q-2}I:W_s\to W_0,
\qquad J B_1^{q-2}I=z.
\tag{10}
\]

This is the first possible opposite-framing zero-weight meson. A word with \(a\) copies of \(B_1\) and \(b\) copies of \(B_2\) connecting this pair of framings must obey

\[
2a-qb=2(q-2).
\]

The shortest solution is \((a,b)=(q-2,0)\); because \(q\) is odd, all further solutions have \(b\) even and larger length. Starting instead from \(W_0\), reaching the last \(J\)-source weight \(q-2\) requires \(2a-qb=q-2\), whose shortest solution is \((a,b)=(q-1,1)\), of length \(q\). The stability bound (4) therefore forces \(d\ge q-1\) before that source weight can occur. This geometric degree equals the degree of the additional vacuum singular vector in the \((2,q)\) minimal model. Equality of these degrees is useful structural evidence, not a proof that the component is exactly the corresponding radical summand.

## Tangent character of the long chain

For a character \(V(t)\), write \(V^*(t)=V(t^{-1})\), and similarly for \(W\). The fixed-point tangent character from the ADHM complex is

\[
\chi_T=(t^2+t^{-q}-1-t^s)VV^*+WV^*+t^sVW^*.
\tag{11}
\]

At (9),

\[
V=t^{-r}\sum_{j=0}^{r}t^{2j},\qquad W=1+t^{-r}.
\]

Use \(t^2+t^{-r-2}-1-t^{-r}=(t^2-1)(1-t^{-r-2})\). The geometric sums telescope, yielding the positive-coefficient character

\[
\begin{aligned}
\chi_T={}&\sum_{\ell=1}^{r+1}t^{2\ell}
+\sum_{j=0}^{r}t^{-r-2-2j}\\
&+\sum_{j=0}^{r}t^{-2r+2j}
+\sum_{j=0}^{r}t^{-r+2j}.
\end{aligned}
\tag{12}
\]

Since \(r\) is odd and \(d=r+1\), the numbers of zero, positive, and negative weights are

\[
n_0=1,\qquad n_+=\frac{3d}{2},\qquad
n_-=\frac{5d}{2}-1.
\tag{13}
\]

On the nonzero regular part of the line, the two attraction conventions therefore give

\[
\Phi_+IC\simeq\mathbb Q[d],\qquad
\Phi_-IC\simeq\mathbb Q[2-d],
\tag{14}
\]

locally, instead of the perverse shift \([1]\). The perversity defect has magnitude \(d-1=q-2\). This is an exact family-dependent obstruction at the first additional singular-vector degree.

More generally, if a smooth symplectic variety has symplectic weight \(s<0\), a tangent weight \(w\) pairs with \(s-w\). Every positive weight therefore pairs with a negative one, and every zero weight pairs with a negative weight \(s\). On a smooth fixed component \(F\),

\[
n_-\ge n_++\dim F.
\]

If \(\dim F>0\), then \(\dim X-2n_+\ge2\dim F>\dim F\), so the local unshifted positive-attraction image of \(\mathbb Q_X[\dim X]\) cannot be perverse. Isolated fixed points can also fail when pairs of negative weights lie strictly between \(s\) and zero, as the degree-two example illustrates. This rules out an automatic concentration in perverse degree zero; it does not rule out using the displaced perverse degrees as a grading for a new polarization theorem.

## Symplectic cyclic intermediate locus

There is an exact intermediate construction that retains a symplectic form. Restrict (2) to \(\mu_r\), where \(r=q-2\). The symplectic character \(s=-r\) becomes trivial. The plane weights become \((2,-2)\) modulo \(r\), and both framing weights become zero.

Because \(\gcd(2,r)=1\), relabel residue classes by multiplication by \(2^{-1}\). Then \(B_1\) and \(B_2\) run in opposite directions around the cyclic quiver with \(r\) vertices, the relation has degree zero, and both framing vectors are at vertex zero. The explicit ADHM equations consequently identify

\[
\mathfrak M(2,d)^{\mu_r}
=\coprod_{\sum v_i=d}\mathfrak M_{\widehat A_{r-1}}(v,2\delta_0).
\tag{15}
\]

This follows directly from the finite-group weight decomposition and the same stability condition; it is the usual McKay quiver mechanism. It must not be confused with the smaller \(\lambda\)-fixed locus.

The degree-one component lies in \(v=\delta_0\), giving \(T^*\mathbb P^1\). The long chain (9) lies in \(v=\delta+\delta_0\), where \(\delta=(1,\ldots,1)\); its cyclic-quiver variety has complex dimension \(2(2\delta_0\cdot v)-(v,Cv)=6\). The residual torus \(\mathbb C^*/\mu_r\) still scales the symplectic form, now with primitive weight \(-1\). Thus the intermediate quiver provides a genuine symplectic representation-theoretic object, but does not remove the final hyperbolic perversity obstruction or furnish the required polarization of the Virasoro quotient.
