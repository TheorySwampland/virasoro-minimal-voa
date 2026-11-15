# Pair-density differential equation

Status: the exact two-particle density satisfies the sixth-order boundary problem derived below. Its positive solution is explicit, but the differential operator is not coercive and its factors do not supply a positive Green-function construction. The obstruction is spectral, not a loss of ellipticity in the open interval. This note derives the equation from the known two-particle metric; it does not independently obtain a higher-particle Ward equation.

## Boundary problem

Use the [two-particle disk weight](../../kernel/jack/README.md) and set

\[
a=\frac{225}{242},\qquad F(x)=x^2K(x),\qquad
\mathscr L=\frac d{dx}\left[x(x+1)\frac d{dx}\right].
\]

Define the cubic

\[
P(u)=(u-12)(u^2+4u-60/11)
=u^3-8u^2-\frac{588}{11}u+\frac{720}{11}.
\]

Since \(\mathscr LP_\nu(1+2x)=\nu(\nu+1)P_\nu(1+2x)\), the density satisfies

\[
\boxed{\quad P(\mathscr L)F=0\quad(x>0),\qquad
F(0)=F'(0)=0,\qquad F''(0)=2a.\quad}
\tag{1}
\]

The boundary condition means the solution regular at zero. More precisely, (1) has a unique solution analytic at zero. Let

\[
s=\sqrt{104/11},\qquad
\lambda_0=12,\quad\lambda_+=-2+s,\quad\lambda_-=-2-s,
\]

\[
\nu_j=-\frac12+\sqrt{\lambda_j+\frac14},\qquad
b_j=\frac{4a}{P'(\lambda_j)}.
\]

The unique solution is

\[
F(x)=\sum_{j\in\{0,+,-\}}b_jP_{\nu_j}(1+2x).
\tag{2}
\]

Indeed the three regular solutions \(P_{\nu_j}\) have linearly independent jets of orders zero, one, and two. The divided-difference identities

\[
\sum_jb_j=\sum_jb_j\lambda_j=0,\qquad
\sum_jb_j\lambda_j^2=4a
\]

give exactly the boundary data in (1). The three complementary local solutions are logarithmic. Their logarithmic coefficients are combinations of the same three analytic solutions, so finiteness of \(F(x)/x^2\) at zero excludes them as well. Thus finite \(K(0)=a\) is an equivalent regularity specification for this local solution space.

An equation written directly for \(K\) is

\[
P(\widetilde{\mathscr L})K=0,\qquad
\widetilde{\mathscr L}=x(x+1)\partial_x^2+(6x+5)\partial_x+6+\frac4x.
\tag{3}
\]

This is just conjugation by \(x^2\); the factorized form is shorter and more informative than an expanded sixth-order equation. Its first regular coefficients are

\[
F(x)=ax^2+\frac{5a}{11}x^4+O(x^5),\qquad
K(x)=a+\frac{5a}{11}x^2+O(x^3).
\]

In particular \(F'''(0)=K'(0)=0\). These coefficients follow directly from (1), not from a numerical fit.

## Exact coefficient recurrence

For \(F=\sum_{n\ge0}f_nx^n\), put \(d_n=n(n+1)\) and \(u_n=(n+1)^2\). The equation is the following explicit recurrence:

\[
\begin{aligned}
0={}&P(d_n)f_n\\
&+u_n\left[d_n^2+d_nd_{n+1}+d_{n+1}^2
-8(d_n+d_{n+1})-\frac{588}{11}\right]f_{n+1}\\
&+u_nu_{n+1}(d_n+d_{n+1}+d_{n+2}-8)f_{n+2}\\
&+u_nu_{n+1}u_{n+2}f_{n+3}.
\end{aligned}
\tag{4}
\]

Since the last coefficient never vanishes for \(n\ge0\), the initial values \(f_0=f_1=0,f_2=a\) determine the regular solution uniquely.

## Boundary source and moment resolvent

Let \(Q_h(x)=Q_{h-1}(1+2x)\), and \(C=h(h-1)\), so \(\mathscr LQ_h=CQ_h\). For two functions define

\[
\mathcal B(f,g)=x(x+1)(f'g-fg').
\]

Repeated integration by parts yields the Green boundary expression for the cubic:

\[
\mathcal B_P(F,Q_h)=
\mathcal B(\mathscr L^2F,Q_h)
+(C-8)\mathcal B(\mathscr LF,Q_h)
+\left(C^2-8C-\frac{588}{11}\right)\mathcal B(F,Q_h).
\tag{5}
\]

At zero,

\[
Q_h(x)=-\frac12\log x+O(1),\qquad
x(x+1)Q_h'(x)\longrightarrow-\frac12.
\]

The boundary data give \(F(0)=\mathscr LF(0)=0\) and \(\mathscr L^2F(0)=4a\). Consequently

\[
\mathcal B_P(F,Q_h)\big|_{x=0}=2a.
\]

At infinity, \(F(x)=O(x^3)\) and \(Q_h(x)=O(x^{-h})\), so the boundary expression vanishes for \(h\ge6\). Applying (5) to \(P(\mathscr L)F=0\) therefore gives

\[
\boxed{\qquad P(C)\int_0^\infty F(x)Q_h(x)\,dx=2a.\qquad}
\tag{6}
\]

Together with

\[
\int_0^\infty x^2Q_h(x)\,dx=\frac2{C(C-2)(C-6)},
\]

this recovers the required spectral multiplier

\[
A(C)=a\frac{C(C-2)(C-6)}{P(C)}.
\]

Thus the moment resolvent is produced by a logarithmic test function detecting a prescribed regular boundary jet. It is not an equation \(P(\mathscr L)F=\delta\) with an ordinary interior positive source. For test functions smooth at zero, the relevant flux boundary terms vanish. Also \(F\sim20b_0x^3\) is not in \(L^2(dx)\), so it is not an \(L^2\) resolvent vector.

## Spectral obstruction to a positive Green mechanism

Set \(x=(\cosh r-1)/2\). Then

\[
\mathscr L=\partial_r^2+\coth r\,\partial_r,
\qquad dx=\tfrac12\sinh r\,dr.
\]

This is the radial Laplacian on the hyperbolic plane. Its regular self-adjoint realization has spectrum \(( -\infty,-1/4]\). The essential facts can be derived directly here. For compactly supported smooth regular radial functions,

\[
0\le\int_0^\infty|u'+u/2|^2\sinh r\,dr
=\int|u'|^2\sinh r\,dr
-\int\left(\frac12\coth r-\frac14\right)|u|^2\sinh r\,dr.
\]

Since \(\coth r\ge1\), this proves \(-\mathscr L\ge1/4\). Under the unitary change \(v=(\sinh r)^{1/2}u\),

\[
-\mathscr L\quad\longleftrightarrow\quad
-\partial_r^2+\frac14-\frac1{4\sinh^2r}.
\]

Plane-wave packets translated to arbitrarily large \(r\) give approximate eigenvectors for every value \(1/4+k^2\), since the last potential tends to zero. This proves the stated spectral interval and supplies the needed continuous-spectrum conclusion without importing a sign assertion.

Now

\[
\lambda_-=-2-\sqrt{104/11}<-\frac14
\]

lies in that continuous spectrum. Thus \(\mathscr L-\lambda_-\) has no bounded inverse on this Hilbert space. Moreover \(P(t)\) changes sign on the spectrum of \(\mathscr L\): for \(t\le-1/4\), the factors \(t-12\) and \(t-\lambda_+\) are both negative, while \(t-\lambda_-\) changes sign at \(\lambda_-\). Hence \(P(\mathscr L)\) is neither positive nor negative semidefinite and has no coercive inverse.

The oscillatory factor is visible without spectral terminology. Write \(\nu_-=-1/2+i\gamma\), where \(\gamma^2=s+7/4>0\). The regular solution transformed by \((\sinh r)^{1/2}\) obeys

\[
v''+\left(\gamma^2+\frac1{4\sinh^2r}\right)v=0.
\]

Sturm comparison gives infinitely many zeros. A single conical factor therefore cannot preserve positivity of boundary data.

There are two different spectral roles here. The positive values \(C=h(h-1)\ge30\) label holomorphic discrete-series towers and enter the metric multiplier \(A(C)\). They are not in the spectrum of the regular radial \(L^2\) realization of \(\mathscr L\). The test solution \(Q_h\) has precisely the logarithmic singularity that excludes it from that regular operator domain. Thus positivity of \(A(C)\) on the discrete-series values and indefiniteness of \(P(\mathscr L)\) on radial \(L^2\) are consistent; one cannot substitute one spectral positivity statement for the other.

Every factor remains a second-order elliptic operator for \(x>0\), and the principal coefficient of \(P(\mathscr L)\) is \([x(x+1)]^3>0\). Calling this a non-elliptic obstruction would be incorrect. The actual failures are coercivity, a maximum principle for the composite operator, and a positive resolvent factorization.

## Why the particular solution is nevertheless positive

The Mehler–Dirichlet transform rewrites (2) as a positive Abel kernel applied to

\[
g(t)=b_0\cosh(\alpha t)+b_+\cosh(\beta t)+b_-\cos(\gamma t),
\]

where \(\alpha=7/2\), \(\beta^2=s-7/4\), and \(\gamma^2=s+7/4\). This function solves the constant-coefficient equation

\[
\left(\partial_t^2-\frac{49}4\right)
\left(\partial_t^2-s+\frac74\right)
\left(\partial_t^2+s+\frac74\right)g=0,
\tag{7}
\]

with even initial data \(g(0)=g''(0)=0\), \(g^{(4)}(0)=4a\). Its Laplace transform, where convergent, is

\[
\int_0^\infty e^{-zt}g(t)\,dt
=\frac{4az}{P(z^2-1/4)}.
\]

The initial cancellations permit the positive decomposition

\[
\begin{aligned}
g(t)={}&b_0\left(\cosh(\alpha t)-1-\frac{\alpha^2t^2}{2}\right)
-|b_+|\left(\cosh(\beta t)-1-\frac{\beta^2t^2}{2}\right)\\
&+b_-\left(\cos(\gamma t)-1+\frac{\gamma^2t^2}{2}\right).
\end{aligned}
\]

The last bracket equals

\[
\gamma^2\int_0^t(t-u)(1-\cos\gamma u)\,du\ge0.
\]

The difference of the two hyperbolic remainders is strictly positive term by term because \(\alpha>\beta>0\) and \(b_0\alpha^4>|b_+|\beta^4\), as bounded exactly in the linked pair-density proof. Thus \(g(t)>0\) for \(t>0\), and the positive Mehler kernel proves \(F(x)>0\), hence \(K(x)>0\).

This argument depends on the residues and boundary cancellations of this particular cubic. It is not positivity of each inverse differential factor. A higher-particle extension would need an analogue of these cancellation and domination inequalities, or a different positive representation.

## Relation to the half-Witt action

The [energy and spectral reduction](../../energy/spectral-reduction.md) determines the positive-mode transpose operators on the polynomial ideal:

\[
A_n^\vee=\sum_i\left(z_i^{n+1}\partial_i+2(n+1)z_i^n\right),\qquad n\ge-1.
\]

A positive local density does not make their adjoints local differential operators. For a candidate measure

\[
d\mu=W(z,\overline z)\prod_i(1-|z_i|^2)^2\frac{dA(z_i)}\pi,
\]

integration by parts gives the precise formal adjoint on the holomorphic ideal:

\[
(A_n^\vee)^*g
=\Pi_{\mathcal I_p,\mu}\!\left[
\sum_i\left(
(n+1)\overline z_i^{\,n}
+\frac{2z_i\overline z_i^{\,n+1}}{1-|z_i|^2}
-\overline z_i^{\,n+1}\partial_{\overline z_i}\log W
\right)g\right],
\tag{8}
\]

where \(\Pi_{\mathcal I_p,\mu}\) is the weighted orthogonal projection onto the closure of \(\mathcal I_p\). This follows first with cutoffs avoiding the boundary and collision locus; extending it requires the corresponding boundary terms to vanish. The pair density and its Vandermonde ideal have sufficient collision vanishing for the indicated formal calculation. Formula (8) exhibits an integral projection, not a closed local Ward operator.

For \(n=-1,0,1\), diagonal Möbius invariance supplies the known global adjoints. For \(n\ge2\), the prescribed positive-mode action alone does not identify (8) with the length-preserving component of a Virasoro negative mode, or supply the lower-length creation and annihilation maps. Those cross-layer identities are exactly the missing additional data in the spectral reduction.

At two particles the multiplicity-free global decomposition allowed the known scalar norm multiplier to be converted into (1). At three particles the quasiprimary multiplicity already prevents a scalar function of the total global Casimir from encoding the metric. Therefore no scalar replacement of \(P(\mathscr L)\) in one radial coordinate can resolve the higher-particle problem. An exact extension needs a compatible system on the multi-variable invariant shape space, together with lower-particle source data and a mechanism selecting its positive solution. This batch supplies the pair boundary problem and a precise obstruction to the simplest positive-Green extrapolation, but no such higher-particle system.
