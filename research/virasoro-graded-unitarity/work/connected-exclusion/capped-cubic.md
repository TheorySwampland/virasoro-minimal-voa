# Quadratic particle growth for the cubic two-current component

Retaining the actual particle-number cap in the jet estimate gives a convergent bound for the genuine positive Gaussian component \(\mathcal P_{33}=\tfrac12W_3^*W_3\) of the connected cubic cumulant. On the \((k,2)\) cluster sector of \(\operatorname{Sym}^pD_2\), put

\[
T=\max\left(1,\left\lceil\frac pk\right\rceil\right),
\qquad \Lambda_T=1+2\log(T+12).
\]

Then, for \(p\ge3\),

\[
\boxed{\quad
0\preceq d\Gamma_3(\mathcal P_{33})
\preceq1058\,kp^2
\left(2\Lambda_T^2+4\Lambda_T+8\right)I.
\quad}
\tag{1}
\]

For \(p<3\), the operator vanishes. Its growth at fixed \(k\) is therefore \(O(kp^2\log^2(p+12))\), uniformly in conformal weight. This concerns the positive oscillator metric and one raw Gaussian component. It is neither a bound for the complete null-optimized negative feature map nor a bound relative to the fermionic reference metric.

The result is compatible with the [divergent absolute-channel criterion](three-body-obstruction.md): that criterion replaces the finite particle count by an unbounded jet occupancy before summing. Here the cap \(\min(p,k(N+1))\) is retained.

## Exact channel norm

Use the [Volterra and Jacobi normalization](../volterra-bound/kernel/README.md). If \(h=N+6\), the squared norm of \(W_3\) on the full cubic primary space is

\[
\lambda_N=
\frac{972}{\Gamma(12)(N+5)(N+6)(2N+11)}\,a_N,
\qquad
a_N=\|\Pi_NF_3\|_{L^2(\mu_4)}^2.
\tag{2}
\]

Here \(\Pi_NF_3\) is the finite vector of degree-\(N\) Jacobi moments; no \(L^2\) assertion about \(F_3\) is needed. The target two-current primary space is one-dimensional whenever nonzero, so the block is rank at most one. Working with the full primary norm only enlarges the estimate on clustered inputs.

## Cumulative posterior estimate

The positive shape function satisfies

\[
0\le F_3(x)\le d_3H(x),\qquad
d_3=\frac{46}{3},\qquad H(x)=\prod_{i=1}^3x_i^{-2}.
\]

For the finite positive posterior kernel \(\xi_m\), its degree-\(n\) eigenvalue is

\[
w_n(m)=\frac{m_{[n]}}{(12+m)_n}.
\]

These eigenvalues decrease with \(n\). Hence, for \(m\ge R\),

\[
w_R(m)\sum_{n=0}^{R}a_n
\le
\iint F_3(x)F_3(y)\xi_m(x,y)\,d\mu_4(x)d\mu_4(y).
\tag{3}
\]

The existing positive-kernel and hypergeometric coefficient estimates give

\[
\iint F_3(x)F_3(y)\xi_m(x,y)\,d\mu_4(x)d\mu_4(y)
\le
\frac{3d_3^2\Gamma(12)}{6^3}
E_3(m)H_{m+2}^{\,2},
\qquad E_3(m)\le e^{33/m}.
\tag{4}
\]

The constant in (4) follows by inserting
\(\int H\,d\mu_4=\Gamma(12)/(6^3\Gamma(6))\) and the exact posterior moment formula, then using
\([z^m]\,{}_2F_1(2,2;4;z)^3\le3\cdot6^3H_{m+2}^2/(m+3)\).

Choose \(m=(R+12)^2\). Directly from the product defining \(w_R\),

\[
-\log w_R(m)
\le\frac{R(R+11)}{m-R+1}<1.
\]

Also \(E_3(m)\le e^{1/4}\) and \(H_{m+2}\le1+2\log(R+13)\). Since \(e^{5/4}<4\), equations (3)–(4) prove

\[
A(R):=\sum_{n=0}^{R}a_n
\le D\,[1+2\log(R+13)]^2,
\qquad
D=\frac{d_3^2\Gamma(12)}{18}.
\tag{5}
\]

This uses one finite positive kernel for the whole prefix. Summing the weaker individual-channel bounds would lose an extra power.

## Keep the particle cap

A normalized cubic primary of degree \(N\) lies in a jet with maximum occupation

\[
J_N=\min\{p,k(N+1)\}
\]

on a clustered \(p\)-particle vector. The [annihilator recurrence](coherent-frame.md), with reduced-density norms bounded by one, gives for \(J_N\ge3\)

\[
\Phi(J_N-3)
=1+3(J_N-3)+3\binom{J_N-3}{2}
\le\frac32J_N^2.
\]

When \(J_N<3\), the cubic annihilator vanishes. The coherent resolution bounds each normalized channel projector by

\[
d\Gamma_3(P_N)
\preceq
\frac{(2N+11)(N+1)}6\,J_N^2\,pI.
\tag{6}
\]

Multiplying by (2) cancels \(2N+11\). Since \((N+1)^2\le(N+5)(N+6)\), summing channels gives

\[
d\Gamma_3(W_3^*W_3)
\preceq
\frac{162}{\Gamma(12)}\,p
\sum_{N\ge0}
\frac{a_N\min\{p,k(N+1)\}^2}{N+1}\,I.
\tag{7}
\]

All terms are nonnegative.

## Summation

For \(n=N+1\), one has \(\min(p,kn)^2/n\le kp\). The part with \(n\le T\) is at most \(kpD\Lambda_T^2\), by (5). For \(n>T\), use \(\min(p,kn)\le p\). Abel summation yields

\[
\sum_{n>T}\frac{a_{n-1}}n
\le D\int_T^\infty
\frac{[1+2\log(x+12)]^2}{x^2}\,dx.
\]

For \(x\ge T\), \(x+12\le(T+12)x/T\). The integral is therefore at most

\[
\frac1T\int_1^\infty
\frac{(\Lambda_T+2\log u)^2}{u^2}\,du
=\frac{\Lambda_T^2+4\Lambda_T+8}{T}.
\]

Because \(p^2/T\le kp\), the complete sum in (7) is at most

\[
Dkp\left(2\Lambda_T^2+4\Lambda_T+8\right).
\]

Finally \(162D/\Gamma(12)=9d_3^2=2116\). Dividing by two for \(\mathcal P_{33}\) gives (1).

## Relation to the reference comparison

For fixed \(k\), the right side of (1) is \(o(p^{2+\varepsilon})\) for every \(\varepsilon>0\). This matches the degree scale suggested by a positive reference-feature lower bound growing as \(p^{\delta_q}\), \(\delta_q>2\). Two essential differences remain: the estimate here is relative to the oscillator norm, whereas the proposed comparison uses \(Q_{\mathrm{ref}}\); and it bounds one raw component, whereas the required negative map is the whole map after singular-ideal optimization and Schur projection. No transfer across either gap is asserted.
