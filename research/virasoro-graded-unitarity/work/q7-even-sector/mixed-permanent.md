# The pure permanent mixed-functional bound

The \(D^{-8}\) contribution to the coherent \(Q_4Q_4\) mixed functional has squared operator norm less than \(5/4\), after division by the norm of the canonical clustered double-pair line, at every even weight \(h\ge30\). This note controls that contribution alone; the endpoint term and quadratic subtraction must be included separately. The result awaits independent review.

## Functional and projection

Put \(N=h-8\), \(x=h(h-1)\), and \(N_Q=6324/245\). In the oscillator polynomial convention, the functional to estimate is

\[
\ell_{8,h}(f)=27\sqrt6\,N_Q
\int_{[0,1]^4}\operatorname{per}_8[G(t_i,t_j)]f(t)\,dt,
\qquad
G(s,t)=\min(s,t)(1-\max(s,t)).
\tag{1}
\]

The notation \(\operatorname{per}_\alpha M=\sum_{\sigma\in S_4}\alpha^{\#\mathrm{cycles}(\sigma)}\prod_iM_{i,\sigma(i)}\) fixes the cycle normalization. The coefficient in (1) comes from the quartic expansion of the primary two-point term \(N_QD^{-8}\) in the [exact mixed-functional identity](double-pair/mixed-functional.md). The companion [double-pair calculation](double-pair/README.md) fixes \(Q_4\), its norm, and the line normalization.

For an oscillator quasiprimary polynomial of degree \(N\), the existing [Jacobi transform](../volterra-bound/kernel/README.md) applies to every positive cycle parameter \(\alpha\). Define

\[
F_{4,\alpha}(u)=\int_{\mathbb R_+^4}
\operatorname{per}_\alpha[\min(r_i,r_j)]e^{-\sum u_ir_i}\,dr.
\]

If \(\psi\) is the divided-Pochhammer transform of \(f\), then

\[
\|f\|^2=(16)_{2N}\|\psi\|_{L^2(\mu_4)}^2,
\qquad
T_\alpha(f)=\frac{\Gamma(h)}{\Gamma(16)}
\langle\psi,F_{4,\alpha}\rangle_{\mu_4}.
\]

Consequently the exact squared functional norm is

\[
\|\ell_{8,h}\|^2
=4374N_Q^2\frac{\Gamma(h)^2}{\Gamma(16)\Gamma(2h)}
\|\Pi_NF_{4,8}\|^2.
\tag{2}
\]

The raw double-pair symbol has squared oscillator norm

\[
G_h=\frac{2\Gamma(h)^2}{\Gamma(2h-1)}P_G(x),
\qquad
P_G(x)=\frac{(x-30)(x-12)(x-2)G(x)}{101606400},
\]

\[
G(x)=x^4-68x^3+1212x^2-5040x+2822400.
\]

Let \(\tau_hG_h\) be the norm after projection onto the true triple-cluster complement. The [exact line projection](../q7-even-recoupling/line/README.md) gives

\[
\tau_h=1-\frac{12s}{(1+3s)(1+2m)},
\qquad
s=\frac{(4)_N}{(12)_N},\quad m\ge0.
\]

For \(N\ge22\), the proved bound \(s<1/45000\) implies \(\tau_h>999/1000\). Dividing (2) by the canonical line norm therefore gives

\[
\frac{\|\ell_{8,h}\|^2}{\tau_hG_h}
=\frac{2187N_Q^2}{\tau_h\Gamma(16)(2h-1)P_G(x)}
\|\Pi_NF_{4,8}\|^2.
\tag{3}
\]

This bounds the restriction of the functional to the double-pair kernel as well, since restricting its source cannot increase its norm.

## Cycle envelope and posterior bound

The cycle trace values used in the earlier Jacobi theorem give, for any positive \(\alpha\),

\[
d_4(\alpha)=\alpha^4+3\alpha^3+\frac{41}{12}\alpha^2+\frac{11}{8}\alpha,
\qquad d_4(8)=\frac{17585}{3}.
\]

Thus \(0\le F_{4,8}\le d_4(8)\prod u_i^{-2}\). The positive posterior kernel, rather than a direct pointwise-to-projection inference, gives

\[
\frac{\|\Pi_NF_{4,8}\|^2}{\Gamma(16)}
\le\frac{d_4(8)^2}{324}
\frac{E_4(M)}{w_N(M)}H_{M+3}^3.
\]

Choose \(M=h^2-65\), exactly as in the earlier quartic tail argument. Its proved estimates are

\[
\frac{E_4(M)}{w_N(M)}\le\exp\left(1+\frac{60}{h^2-65}\right),
\qquad
H_{M+3}<1+2\log h.
\]

Combining with (3) yields

\[
\frac{\|\ell_{8,h}\|^2}{\tau_hG_h}
\le\frac{1000}{999}\frac{27N_Q^2d_4(8)^2}{4}
\frac{\exp(1+60/(h^2-65))(1+2\log h)^3}
{(2h-1)P_G(h(h-1))}.
\tag{4}
\]

All dependence on the cycle parameter is in \(d_4(8)\). The posterior kernel, gamma cancellation, and excitation \(N\) are unchanged.

## Uniform endpoint

The right side of (4) decreases for \(h\ge30\). For the three linear factors of \(P_G\), each logarithmic derivative in \(h\) exceeds \(2/h\). For its remaining factor,

\[
xG'(x)-4G(x)=68x^3-2424x^2+15120x-11289600>0
\qquad(x\ge870).
\]

All coefficients after the shift \(x=870+y\) are positive. Also \(G(x)>0\) there. Hence the logarithmic derivative of \(P_G(h(h-1))\) exceeds \(14/h\), and that of the full denominator exceeds \(15/h\). The logarithmic numerator contributes less than \(6/h\), while its exponential factor decreases. This proves monotonicity on the full continuous tail.

At \(h=30\), one has \(P_G(870)=3257240374960\), \(\log30<7/2\), and

\[
\exp\left(1+\frac{60}{835}\right)
<\frac{11}{4}\frac{167}{155}<3.
\]

Substitution in (4) gives the exact uniform bound

\[
\boxed{\quad
\frac{\|\ell_{8,h}\|^2}{\tau_hG_h}
<\frac{8510704139596800}{6884050132350391}
<\frac54\qquad(h\ge30\text{ even}).
\quad}
\]

The elementary exponential bounds, polynomial shift, and rational endpoint are recorded by [mixed-certificate.py](mixed-certificate.py) in [mixed-certificate.json](mixed-certificate.json). This is one analytic tail with a single rational endpoint, not a new increasing-weight scan.
