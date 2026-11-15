# Endpoint functional tail

Status: the normalized endpoint contribution to the `q=7` quartic mixed functional has squared operator norm less than `26000` for every even weight `h≥68`. The separate exact finite bridge extends this to every even `h≥30`. The analytic estimate uses a finite homogeneous reproducing kernel after applying quasiprimary translation invariance. It retains the correct Gaussian normalization and requires no large-weight scan. The result remains pending independent review.

## Normalization

Use the [mixed functional](double-pair/mixed-functional.md). A quartic quasiprimary symbol is a symmetric homogeneous polynomial `f` of degree `N=h-8` in four variables, with

\[
\sum_i\partial_i f=0,
\qquad
\|z_1^{k_1}\cdots z_4^{k_4}\|^2
=\prod_i\binom{k_i+3}{3}^{-1}.
\]

Define

\[
J_4(f)=\int_0^1\int_0^1 w(t,s)f(0,1,t,s)\,dt\,ds,
\]

\[
w(t,s)=\operatorname{per}_4[G(t_i,t_j)]_{t_1=t,t_2=s}
=16t(1-t)s(1-s)+4G(t,s)^2,
\]

where `G(t,s)=min(t,s)(1-max(t,s))`. Positive semidefiniteness of `G` gives

\[
0\le w(t,s)\le20t(1-t)s(1-s).
\tag{1}
\]

At `c=-68/7`, the coefficient multiplying this integral in the actual mixed functional is

\[
27\sqrt6\,b,\qquad
b=24c\left(\frac{5c+22}{30}\right)^2
=-\frac{1568352}{8575}.
\]

The unprojected double-pair line has oscillator norm `2f_hP_G(x)`, where

\[
x=h(h-1),\qquad
f_h=\binom{2h-2}{h-1}^{-1},
\]

\[
P_G(x)=\frac{(x-30)(x-12)(x-2)
(x^4-68x^3+1212x^2-5040x+2822400)}{101606400}.
\]

The canonical cluster projection retains a factor `τ_h≥999/1000` for `h≥28`, as supplied by the preceding overlap estimate. Accordingly the endpoint squared norm after unit-line normalization is bounded by

\[
\frac{4374b^2}{2\tau_h f_hP_G(x)}\|J_4\|^2.
\tag{2}
\]

There is no additional factor `h-1`: this is the mixed `QQ` functional, rather than the extreme coefficient of a two-current state.

## Centered reproducing estimate

Translation invariance gives

\[
f(0,1,t,s)=f(-1/2,1/2,t-1/2,s-1/2).
\]

The reproducing kernel of all homogeneous degree-`N` polynomials in the product `D_2` space has diagonal

\[
4^{-N}[z^N](1-z)^{-8}
(1-a_t z)^{-4}(1-a_s z)^{-4},
\qquad a_t=(2t-1)^2,\quad a_s=(2s-1)^2.
\]

Put

\[
S_N(a)=\sum_{k=0}^N\binom{k+3}{3}a^k.
\]

Bounding the endpoint coefficient `binom(N-r-s+7,7)` by `binom(N+7,7)` gives

\[
|f(0,1,t,s)|
\le2^{-N}\binom{N+7}{7}^{1/2}
\sqrt{S_N(a_t)S_N(a_s)}\,\|f\|.
\tag{3}
\]

This uses the full homogeneous space only after the exact quasiprimary translation identity. Restricting back to the actual triple-cluster and double-pair-kernel source can only reduce the norm.

Define

\[
I_N=\int_0^1 t(1-t)\sqrt{S_N((2t-1)^2)}\,dt.
\]

Combining (1) and (3) yields

\[
\|J_4\|^2\le400\,4^{-N}\binom{N+7}{7}I_N^4.
\tag{4}
\]

Two elementary bounds control the endpoint singularities:

\[
S_N(a)\le(1-a)^{-4},\qquad
S_N(a)\le\binom{N+4}{4}.
\]

Split the integral at `δ=1/(N+4)` and `1-δ`. On the two endpoint pieces, use

\[
\sqrt{\binom{N+4}{4}}\le\frac{(N+4)^2}{4},
\]

which bounds their combined contribution by `1/4`. On the middle piece use `1-a=4t(1-t)`. Its integral is at most

\[
\frac1{16}\int_\delta^{1-\delta}\frac{dt}{t(1-t)}
=\frac18\log(N+3).
\]

Consequently

\[
\boxed{\quad I_N\le\frac14+\frac18\log(N+3).\quad}
\tag{5}
\]

This retains the finite-degree cutoff in the reproducing kernel; replacing it by an infinite kernel would give a spurious logarithmic divergence.

## Monotone tail

Put `j(h)=1/4+(1/8)log(h-5)`. Equations (2), (4), and (5) give the explicit bound

\[
\mathcal B(h)=
\frac{4374b^2\cdot400\cdot4^{-(h-8)}
\binom{h-1}{7}\binom{2h-2}{h-1}j(h)^4}
{2(999/1000)P_G(h(h-1))}.
\tag{6}
\]

It decreases over integer `h≥30`. First, `4^{-(h-1)}binom(2h-2,h-1)` decreases by the elementary central-binomial ratio. For the remaining factors, write

\[
G(x)=x^4-68x^3+1212x^2-5040x+2822400.
\]

For `x≥870`, both `G(x)` and

\[
xG'(x)-3G(x)
=x^4-1212x^2+10080x-8467200
\]

are positive: all coefficients after shifting `x` by 870 are positive. Each of the three linear factors of `P_G` has logarithmic derivative greater than `1/x`. Therefore

\[
\frac{xP_G'(x)}{P_G(x)}>6.
\]

The logarithmic derivative of the remaining numerator is at most

\[
\frac7{h-7}+\frac2{h-5},
\]

whereas the denominator contributes more than `12/h`. The difference is positive for `h≥30`, because its numerator after clearing positive denominators is

\[
3h^2-95h+420=3(h-30)^2+85(h-30)+270>0.
\]

This proves the required monotonicity, rather than inferring it from numerical values.

At `h=68`, use `log63<25/6`, so `j(68)<37/48`. Exact rational substitution in (6) gives

\[
\mathcal B(68)<
\frac{224367309728571907335382700207332645810429661759625}
{8659027248193049641327455877246876039015038976}
<26000.
\tag{7}
\]

The elementary inequalities and rational endpoint are certified by [endpoint-tail.py](endpoint-tail.py), with output in [endpoint-tail.json](endpoint-tail.json).

Thus the endpoint operator norm is less than `sqrt(26000)<162` for all even `h≥68`. The separately bounded smooth `D^-8` and quadratic-subtraction terms together have norm less than `5/4`. The complete normalized mixed functional therefore has squared norm less than `164²=26896<30000` throughout this tail.

## Finite bridge

The finite even range `30≤h≤66` is covered by the [exact centered homogeneous-kernel calculation](endpoint-prefix.md), with [certificate](endpoint-prefix.json). All nineteen cases have squared norm below `26000`; the largest certified bound occurs at weight thirty and is approximately `25305.5807031`. Joining this finite bridge with (7) proves the endpoint bound at every even weight `h≥30`. Consequently the complete mixed functional has squared norm below `26896<30000` throughout that range. Its combination with the diagonal estimates and the already treated lower weights is the final quartic Schur argument, recorded separately.
