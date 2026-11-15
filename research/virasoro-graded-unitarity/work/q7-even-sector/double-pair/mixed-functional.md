# Mixed double-pair functional

Status: exact conformal-transformation identity and oscillator normalization. The [completed even-sector argument](../README.md) bounds the resulting projected functional uniformly at every even weight \(h\ge30\), using analytic estimates and an exact scalar prefix certificate. The result remains pending independent review.

## Transformation

Write \(\mathcal S=S(f)\) for the Schwarzian derivative, and distinguish the weight-four field \(Q\) from the Hill potential \(q=\mathcal S/2\). For

\[
Q=:TT:-\frac3{10}\partial^2T,
\qquad
A_c=\frac{5c+22}{30},\qquad
B_c=\frac{c(5c+22)}{720},
\]

the exact transformation is

\[
Q(z)\longmapsto f'(z)^4Q(f(z))
+A_c\mathcal S(z)f'(z)^2T(f(z))
+B_c\mathcal S(z)^2.
\tag{1}
\]

This follows from the singular OPE

\[
T(z)Q(w)\sim
\frac{(c+22/5)T(w)}{(z-w)^4}
+\frac{4Q(w)}{(z-w)^2}
+\frac{\partial Q(w)}{z-w}.
\]

The coefficient of the fourth-order pole fixes \(6A_c=c+22/5\). Applying the transformation twice and using the Schwarzian chain rule fixes the identity coefficient \(B_c=cA_c/24\). Thus (1) is obtained by integrating the Ward identity, without assuming that \(Q\) is a Virasoro primary.

Let

\[
D(z,w)=\frac{f(z)-f(w)}{\sqrt{f'(z)f'(w)}},
\qquad
N_Q=\frac{c(5c+22)}{10}.
\]

Since the vacuum two-point function of \(Q\) with \(T\) vanishes, the coherent matrix element is exactly

\[
\boxed{\quad
\langle Q(z)Q(w)\,U(y)\rangle
=N_QD(z,w)^{-8}
+\frac c2A_c^2\mathcal S(z)\mathcal S(w)D(z,w)^{-4}
+B_c^2\mathcal S(z)^2\mathcal S(w)^2.
\quad}
\tag{2}
\]

Here \(U(y)\) is the coherent vacuum state in Bochner coordinates; the conformal map is the one associated with those coordinates. In particular \(\mathcal S\) is linear in \(y\).

## Polynomial convention

Use the standard polynomial realization of \(D_2\), with \(\|x^k\|^2=k!/(4)_k\). The oscillator vector \(L_{-n}\Omega\) corresponds to

\[
\phi_n(x)=\frac1{\sqrt2}\frac{(4)_{n-2}}{(n-2)!}x^{n-2},
\qquad
\|\phi_n\|^2=\frac{n^3-n}{12}.
\]

A quartic oscillator vector corresponds to a symmetric polynomial \(F(t_1,t_2,t_3,t_4)\), with the product \(D_2^{\otimes4}\) norm. For a product of four basis vectors the convention is

\[
F=\frac1{\sqrt{4!}}\sum_{\sigma\in S_4}
\prod_{i=1}^4\phi_{n_i}(t_{\sigma(i)}).
\]

The Hill potential is

\[
q(t)=\frac12\sum_{n\ge2}(n^3-n)y_nt^{n-2}.
\]

Each insertion of \(q(t)\) therefore acts by \(3\sqrt2\) times evaluation in this polynomial normalization.

Put \(G(t,s)=\min(t,s)(1-\max(t,s))\), and define

\[
I_\alpha(F)=\int_{[0,1]^4}\operatorname{per}_\alpha(G(t_i,t_j))F(t_1,t_2,t_3,t_4)\,dt,
\]

\[
J_4(F)=\int_{[0,1]^2}
\operatorname{per}_4(G(t_i,t_j))F(0,1,t_1,t_2)\,dt_1dt_2,
\qquad
E(F)=F(0,0,1,1).
\]

The \(\alpha\)-permanent uses the cycle weight \(\alpha^{\#\mathrm{cycles}}\). The Hill/Fredholm identity gives \(D(0,1)^{-\alpha}=\det(I-Gq)^{-\alpha}\). Its degree-\(p\) coefficient has the factor \(1/p!\).

## Quartic functional

Taking homogeneous degree four in (2) gives the exact functional

\[
\boxed{\quad
\mathcal L_Q(F)=27\sqrt6\,
\bigl[N_QI_8(F)+24cA_c^2J_4(F)+384B_c^2E(F)\bigr].
\quad}
\tag{3}
\]

For clarity, the first coefficient is \((3\sqrt2)^4/\sqrt{4!}=27\sqrt6\). In the second term, \(\mathcal S(0)\mathcal S(1)=4q(0)q(1)\) and the degree-two Fredholm coefficient is \(\frac12\operatorname{per}_4\); relative to the quartic normalization this leaves the factor \(24cA_c^2\). In the last term, \(\mathcal S(0)^2\mathcal S(1)^2=16q(0)^2q(1)^2\), which gives the factor \(384B_c^2\).

If \(F\) lies in the double-pair restriction kernel, then \(E(F)=0\). Triple clustering alone does not imply that vanishing at even weight.

The corresponding degree-four functional for the quadratic stress OPE is

\[
\mathcal L_T(F)=27\sqrt6\,\frac c2 I_4(F).
\tag{4}
\]

Indeed its coherent matrix element is \((c/2)D^{-4}+(c^2/144)\mathcal S(0)\mathcal S(1)\), and the latter term has degree two, not four.

At even weight \(h\), let \(P_M(x),P_T(x)\) be the exact global polynomials in [the line note](README.md), with \(x=h(h-1)\). The complete quadratic-subtracted mixed functional is therefore

\[
\boxed{\quad
\mathcal L_{[2]}(F)=27\sqrt6\left[
N_QI_8(F)+24cA_c^2J_4(F)+384B_c^2E(F)
-\frac{P_M(x)}{P_T(x)}\frac c2 I_4(F)
\right].
\quad}
\tag{5}
\]

At the target charge, \(c=-68/7\), \(N_Q=6324/245\), \(A_c=-31/35\), and \(B_c=527/1470\). On the double-pair kernel the endpoint term in (5) vanishes, leaving one four-variable \(\operatorname{per}_8\) integral, one endpoint-inserted two-variable \(\operatorname{per}_4\) integral, and one four-variable \(\operatorname{per}_4\) subtraction. Their cancellation should be retained when estimating the functional.

## Source normalization

For a homogeneous quasiprimary input of weight \(h\), conformal covariance gives

\[
\langle Q(z)Q(w),U_4F\rangle
=(z-w)^{h-8}\,S(v_h,U_4F).
\]

Evaluating at \((z,w)=(1,0)\) therefore reads the mixed Gram functional directly; there is no extra factor of \(h-1\). Such a factor appears in the separate two-current extreme-coefficient convention and must not be imported here.

The oscillator squared norm of the unprojected source symbol is

\[
g_4(\psi_h,\psi_h)=2f_hP_G(x),
\qquad
f_h=\frac{\Gamma(h)^2}{\Gamma(2h-1)}.
\]

Thus the squared mixed functional per oscillator-unit unprojected line is \(\|\mathcal L_{[2]}|_K\|^2/(2f_hP_G(x))\). For the canonical clustered source \(d_h=\Pi_{\mathcal C}\psi_h\), replace the denominator by \(g_4(d_h,d_h)\), or divide further by the known cluster-retention factor \(g_4(d_h,d_h)/g_4(\psi_h,\psi_h)\).

Equation (5) concerns the form after subtracting \(G_2\). The final cubic Schur subtraction adds a positive semidefinite form at \(q=7\). A proof may discard that entire positive form consistently, but must not mix its diagonal estimate with unrelated mixed-block estimates.

More concretely, choose the actual \(QQ\) OPE quasiprimary as the lift of the surviving line, and the Bochner lifts \(U_4F\) for the complementary kernel. The line lift need not equal its canonical Bochner lift modulo \(G_2\); it may contain a cubic component. Formula (5), the raw line norm, and the existing kernel estimate all refer to this legitimate common choice of representatives after removing \(G_2\). If that whole block is positive, removing \(G_3/G_2\) increases it as a quadratic form. This avoids an unjustified identification of the raw \(QQ\) mixed block with the already cubic-orthogonal mixed block.
