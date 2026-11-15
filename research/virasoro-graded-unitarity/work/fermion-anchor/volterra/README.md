# Normalized Volterra functional

Status: exact positive-density integral representation with all factorial and current normalizations fixed. The direct corrected-functional estimate (6) remains unproved, but is no longer needed to close Lee–Yang degree four: the [Jacobi tail and prefix proof](../../volterra-bound/kernel/README.md) bounds the raw maps, and the [combined-sector correction](../../volterra-bound/correction/README.md) controls their Schur subtraction. This yields the [all-weight quartic theorem](../../quartic/lee-yang-theorem.md). The stronger direct target below is retained as an unused route.

## Schwarzian determinant

The [Schwarzian and determinant construction](../volterra.md) supplies

\[
S(w)=\sum_{n\ge2}(n^3-n)y_nw^{n-2},\qquad
u''+\frac S2u=0,\quad u(0)=0,\quad u'(0)=1.
\]

The two-current coherent coefficient at the pair of positions `0,w` is

\[
u(w)^{-2}-w^{-2}.
\]

Set `Q=S/2`. At `w=1`, the Volterra equation is

\[
u(t)=t-\int_0^t(t-s)Q(s)u(s)\,ds.
\]

Let `G(t,s)=min(t,s)(1-max(t,s))` be the Dirichlet Green kernel on `[0,1]`. For ordered points `0<t_1<⋯<t_p<1`,

\[
\det[G(t_i,t_j)]_{i,j=1}^p
=t_1(t_2-t_1)\cdots(t_p-t_{p-1})(1-t_p).
\]

These determinants agree termwise with the iterated Volterra coefficients, hence formally

\[
u(1)=\det(I-GQ).
\]

Expanding `det(I-GQ)^{-2}` by cycles gives its degree-`p` coefficient

\[
\frac1{p!}\int_{[0,1]^p}\operatorname{per}_2[G(t_i,t_j)]
\prod_iQ(t_i)\,dt_i,
\]

where

\[
\operatorname{per}_2G=\sum_{\sigma\in\mathfrak S_p}
2^{\#\mathrm{cycles}(\sigma)}\prod_iG(t_i,t_{\sigma(i)}).
\]

This is a positive density. The Green kernel is positive semidefinite and nonnegative pointwise, so `G_ij≤sqrt(G_iiG_jj)` and

\[
0\le\operatorname{per}_2G\le(p+1)!\prod_it_i(1-t_i).
\tag{1}
\]

At `p=4`, the right side is `120∏t_i(1-t_i)`. The coefficient before coherent differentiation includes `1/4!`; its density envelope is therefore `5∏t_i(1-t_i)`. Keeping this distinction avoids a factor-of-twenty-four error.

## Gaussian normalization

Realize the standard lowest-weight-two disk module `D_2` with

\[
\|z^k\|^2=\frac{k!}{(4)_k}
=\binom{k+3}{3}^{-1}.
\]

Its disk measure is `3(1-|z|²)²dA/π`. The Virasoro tangent generator `E_n=L_{-n}Ω` maps to

\[
\phi_n(t)=\frac1{\sqrt2}\binom{n+1}{3}t^{n-2},
\qquad
\|\phi_n\|^2=\frac{n^3-n}{12}=A_n.
\]

Thus

\[
Q(t)=6\sum_nA_ny_nt^{n-2}
=3\sqrt2\sum_ny_n\phi_n(t).
\]

For a degree-`p` commuting symbol `v=E_(n_1)⋯E_(n_p)`, its tensor realization is

\[
f_v(t_1,\ldots,t_p)
=\frac1{\sqrt{p!}}\sum_{\sigma\in\mathfrak S_p}
\prod_i\phi_{n_i}(t_{\sigma(i)}).
\]

This convention gives exactly `∥f_v∥²=g_p(v,v)`, where the Gaussian coherent kernel is `A^p/p!`. It handles repeated mode indices without an extra multiplicity factor.

Coherent differentiation of the determinant coefficient now gives the two-current coefficient functional

\[
C_p(v)=\frac{(3\sqrt2)^p}{\sqrt{p!}}
\int_{[0,1]^p}\operatorname{per}_2G\,f_v(t)\,dt.
\tag{2}
\]

For total weight `h`, conversion from the two-current coefficient to the coefficient `ℓ(v)` of `a_(-1)b_(-(h-1))Ω` introduces the factor `-(h-1)^{-1}`. Consequently at degree four,

\[
\boxed{\quad
\ell_4(v)=-\frac{27\sqrt6}{h-1}
\int_{[0,1]^4}\operatorname{per}_2G\,f_v(t)\,dt.
\quad}
\tag{3}
\]

There are two direct normalization checks. At degree one, (2) gives `C_1(E_n)=n-1`, and hence `ℓ(E_n)=-1`, agreeing with the explicit fermion stress vector. At degree two and weight six, the Gaussian symbol of `E_4E_2-(5/8)E_3²` is `(5/sqrt2)(t_1-t_2)²`; integration gives `C_2=15/28`, hence `ℓ=-3/28`, exactly the previously recorded two-fermion coefficient. These checks calibrate the new integral formula; they do not rerun the positivity tests.

## Rank-one norm and parity

For a bilinear quasiprimary of even weight `h`, the coefficients with extreme coefficient one are

\[
d_j=(-1)^{j-1}\frac{(h-1)!}{j!(h-j)!},\qquad 1\le j\le h-1.
\]

This follows from `(j+1)d_(j+1)+(h-j)d_j=0`, the `L_1` relation. Vandermonde summation gives its fermion-sector norm magnitude

\[
\sum_{j=1}^{h-1}j(h-j)d_j^2
=\binom{2h-2}{h-2}=:B_h.
\]

The Gaussian pairing matrix `Z` is symmetric. Its two-fermion image therefore lies in `Sym²(D_1)`, which has quasiprimary weights `2,4,6,…`. Equivalently the coefficients above satisfy `d_(h-j)=(-1)^h d_j`; symmetry excludes odd `h`. Thus every odd-weight quartic quasiprimary has identically zero two-fermion component. The quadratic quasiprimary line also exists only at even weights, so there is no quadratic Schur subtraction at odd weights.

Together with the six-fermion bound this gives the [odd-weight quartic theorem](../../quartic/odd-weight.md). The missing two-fermion estimate is confined to even-weight new quasiprimary layers. This parity statement concerns the new quasiprimary sector; descendants from even-weight quasiprimary sectors must still be treated through their originating even sector.

## Exact even-weight target

Let

\[
\mathcal V_h=\left\{f\in\Delta^2\operatorname{Sym}^4:
\deg f=h-8,\quad \sum_i\partial_if=0\right\}
\]

with the product `D_2` norm above, and define

\[
T_h(f)=\int_{[0,1]^4}\operatorname{per}_2G\,f(t)\,dt.
\]

For the raw Bochner quartic lift, the relative negative two-fermion magnitude is

\[
\zeta_h^{\mathrm{raw}}
=\frac{4374B_h}{(h-1)^2}\|T_h\|_{\mathcal V_h^*}^2.
\tag{4}
\]

Let `q_h` be any nonzero quadratic quasiprimary at the same even weight and let

\[
b_h(f)=\frac{S_{-2}(q_h,U_4(f))}{S_{-2}(q_h,q_h)}.
\]

After subtracting the quadratic line, the functional in (4) is replaced by

\[
T_h^{\mathrm{adj}}(f)
=T_h(f)+\frac{h-1}{27\sqrt6}b_h(f)\ell(q_h).
\tag{5}
\]

This is independent of the normalization of `q_h`. The precise sufficient estimate left by the two-anchor argument is

\[
\boxed{\quad
\|T_h^{\mathrm{adj}}\|_{\mathcal V_h^*}^2
<\frac{4(h-1)^2}{1575\binom{2h-2}{h-2}}
\qquad(h\ge20\text{ even}).
\quad}
\tag{6}
\]

The factor `4/1575` follows by dividing the required two-fermion bound `1944/175` by `4374`; this is the normalized remaining inequality, including the quadratic subtraction.

If `K_(V_h)` is the Gaussian reproducing kernel of this finite-dimensional hard-core quasiprimary space, the raw dual norm has the exact kernel expression

\[
\|T_h\|^2
=\int_{[0,1]^4}\int_{[0,1]^4}
\operatorname{per}_2G(t)\operatorname{per}_2G(s)
K_{\mathcal V_h}(t,s)\,dt\,ds.
\tag{7}
\]

This keeps the quasiprimary and clustering projections inside the estimate. Replacing them by unrestricted pointwise bounds loses the cancellations visible in the exact low-weight values.

## Quantitative gap

The already completed exact [rank-one calculation](../../quartic/two-fermion.json) gives the adjusted relative magnitudes

| Weight | Full quartic quasiprimary space | Hard-core subspace |
| --- | ---: | ---: |
| 20 | 10.1162492805 | 0.00171941690928 |
| 24 | 5.12186544808 | 0.00734986735175 |

These data have not been extended in this task and do not imply monotonicity. They show considerable room on the hard-core space, but only a narrow margin for a full-space estimate at the first weight.

Translation invariance permits replacing `t_i` by `t_i-1/2`. If `N=h-8`, homogeneity supplies `2^{-N}` when the centered cube is rescaled to `[-1,1]^4`; its square cancels the exponential `4^h` growth of `B_h`. What remains is a polynomial-in-weight estimate. The unrestricted homogeneous evaluation bound contains `binom(N+15,15)`, which is too large to prove (6) with the available endpoint bounds. Applying the positive envelope (1) and taking absolute values before the quasiprimary projection has not yielded a uniform constant below the target.

The next analytic step is therefore a bound on the projected integral functional (7), or an equivalent Jacobi/recoupling estimate, retaining the translation and hard-core constraints before absolute values. The bounded coefficient and finite-matrix evidence above are not a substitute for that bound. No new numerical fit, weight scan, or claimed even-weight theorem is included here.
