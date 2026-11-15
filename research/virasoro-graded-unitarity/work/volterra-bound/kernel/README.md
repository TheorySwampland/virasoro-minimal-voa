# Jacobi tail bound

Status: a complete analytic estimate bounds the full cubic two-current norm by `2` for every weight `h≥58`, and the full quartic two-current norm by `41/4` for every weight `h≥212`. The exact scalar-prefix certificate then proves these bounds for all `h≥12` and all `h≥20`, respectively. The argument retains the quasiprimary projection exactly. It does not require the hard-core restriction, so it also applies there. The quadratic correction is a separate part of the coordinated proof. These computer-assisted results remain pending independent review.

## Statement

Let `R_p(h)` be the relative squared norm of the degree-`p` Bochner two-current map on the full Gaussian quasiprimary space at weight `h`, with the normalization in [the Volterra reduction](../../fermion-anchor/volterra/README.md). In particular, the bilinear quasiprimary with extreme coefficient one has squared norm magnitude `binom(2h-2,h-2)`.

For `p=3,4`, put

\[
m=h^2-4p^2-1,\qquad
C_3=3174,\qquad C_4=\frac{1374987}{32}.
\]

The general bound established below is

\[
\boxed{\quad
R_p(h)\le
\frac{C_p\exp\!\left(1+\frac{p(4p-1)}{m}\right)
(1+2\log h)^{p-1}}
{(h-1)h(2h-1)}.
\quad}
\tag{1}
\]

It applies when `N=h-2p≥1`. The right side decreases with `h` in the ranges used here. Elementary rational endpoint certificates give

\[
R_3(h)<\frac{1348237}{705280}<2
\quad(h\ge58),
\tag{2}
\]

\[
R_4(h)<\frac{11136936371}{1099333632}<\frac{41}{4}
\quad(h\ge212).
\tag{3}
\]

Odd-weight two-current quasiprimary maps vanish, but no parity simplification is needed for the estimates. The only finite even-weight prefixes left for the indicated target bounds are cubic weights `12,…,56` and quartic weights `20,…,210`. This is an analytic tail theorem, rather than an extended finite positivity cutoff.

## Quasiprimary norm as a Jacobi norm

Let `f(z)=Σ_(|k|=N)c_k z^k` be a polynomial in `p` variables, with product `D_2` norm

\[
\|f\|^2=\sum_{|k|=N}|c_k|^2\prod_i\frac{k_i!}{(4)_{k_i}}.
\]

Its quasiprimary condition is `Σ_i∂_i f=0`. Define the divided-Pochhammer polynomial

\[
\psi(x)=\sum_{|k|=N}\frac{c_kx^k}{\prod_i(4)_{k_i}}.
\]

Then

\[
\sum_i\partial_if=0
\quad\Longleftrightarrow\quad
\sum_i(x_i\partial_i^2+4\partial_i)\psi=0.
\tag{4}
\]

For example, the coefficient contributed by `x_i^(k_i)` under the second operator is `k_i(k_i+3)/(4)_(k_i)=k_i/(4)_(k_i-1)`, proving the equivalence coefficientwise.

Let `μ_4` be the probability distribution `Dirichlet(4,…,4)` on the `(p-1)`-simplex. The exact norm identity is

\[
\boxed{\quad \|f\|^2=(4p)_{2N}\|\psi\|_{L^2(\mu_4)}^2.\quad}
\tag{5}
\]

Moreover, `ψ` restricted to the simplex belongs to the orthogonal Jacobi space of exact degree `N`. A self-contained proof can be given with normalized Laguerre polynomials. The map

\[
z^k\longmapsto\frac{k!}{(4)_k}L_k^{(3)}(x)
\]

is an isometry from the one-variable disk model to the corresponding polynomial subspace for the `Gamma(4,1)` probability measure. Under this map `∂_z` becomes `-(x∂_x²+4∂_x)`. The tensor image of a homogeneous quasiprimary is therefore harmonic for the operator in (4). Since it is also an eigenvector of the Laguerre number operator, it is homogeneous of degree `N` and equals `(-1)^Nψ`. Separating independent gamma variables into their sum `r~Gamma(4p,1)` and their Dirichlet proportions proves (5). The angular part of (4) is the Dirichlet Jacobi operator with eigenvalue `-N(N+4p-1)`, proving the exact-degree assertion.

The [supporting Jacobi note](jacobi/README.md) gives an alternative proof via Euclidean harmonic polynomials, and identifies the hard-core restriction as a kernel of beta conditional averages. The present tail bound applies to the full Jacobi degree space and hence needs no estimate of that additional restriction.

## Fixed simplex density

Write

\[
T_p(f)=\int_{[0,1]^p}\operatorname{per}_2G(t)f(t)\,dt,
\qquad G(t,s)=\min(t,s)(1-\max(t,s)).
\]

Because `f(t)=E[ψ(t_1X_1,…,t_pX_p)]` for independent `X_i~Gamma(4,1)`, changing variables and separating their total radius gives

\[
T_p(f)=(4p)_N\int\psi(x)W_N(x)\,d\mu_4(x),
\]

\[
W_N(x)=\int_{[0,1]^p}\operatorname{per}_2G(t)
\prod_it_i^{-4}\left(\sum_i\frac{x_i}{t_i}\right)^{-(N+4p)}dt.
\]

The substitution `t_i=(1+r_i)^{-1}` makes the key cancellation explicit:

\[
G(t_i,t_j)=\frac{\min(r_i,r_j)}{(1+r_i)(1+r_j)},
\qquad t_i^{-4}dt_i=(1+r_i)^2dr_i.
\]

Every permutation product in the permanent has precisely the cancelling denominator `∏(1+r_i)²`. Therefore, if

\[
F_p(x)=\int_{\mathbb R_+^p}
\operatorname{per}_2[\min(r_i,r_j)]
e^{-\sum_i x_ir_i}\,dr,
\tag{6}
\]

then a scalar Laplace transform and homogeneity of the permanent give

\[
W_N(x)=\frac{\Gamma(N+2p)}{\Gamma(N+4p)}F_p(x),
\]

and hence

\[
\boxed{\quad
T_p(f)=\frac{\Gamma(N+2p)}{\Gamma(4p)}
\langle\psi,F_p\rangle_{\mu_4}.
\quad}
\tag{7}
\]

Thus all weights use one fixed positive rational shape function `F_p`. It is rational because splitting the positive orthant into ordered chambers turns `min(r_i,r_j)` into a polynomial and its Laplace integral into rational functions of partial sums of the `x_i`.

Combining (5), (7), the current normalization `(3sqrt2)^p/sqrt(p!)`, and the bilinear quasiprimary norm yields the exact projected formula

\[
\boxed{\quad
R_p(h)=\frac{18^p}{p!\,\Gamma(4p)(h-1)h(2h-1)}
\|\Pi_NF_p\|_{L^2(\mu_4)}^2,
\qquad N=h-2p.
\quad}
\tag{8}
\]

Here `Π_NF_p` means its finite collection of degree-`N` polynomial moments; `F_p` need not belong to `L²`. It belongs to `L¹`, and every polynomial moment is finite. Symmetry of `F_p` makes the projection symmetric, so enlarging from symmetric tensors to all Jacobi polynomials does not change this norm.

## Sharp cycle envelope

Put `H(x)=∏_i x_i^(-2)`. The ratio of a cycle of length `l` in (6) to the corresponding factors of `H` is

\[
\prod_{i=1}^l x_i\,
E\!\left[\prod_{i=1}^l\min(R_i,R_{i+1})\right],
\qquad R_i\sim\operatorname{Exp}(x_i),\quad R_{l+1}=R_1.
\]

Define `B_i:L²(Exp(x_i))→L²(R_+,dt)` by kernel `sqrt(x_i)1_(t<r)`. Then `B_i*B_j` has kernel `sqrt(x_ix_j)min(r,s)`, and the cycle ratio equals `Tr(K_1⋯K_l)`, where

\[
K_i(t,s)=x_i e^{-x_i\max(t,s)}.
\]

All `K_i` are unitarily dilated copies of the positive trace-class operator `K(t,s)=e^{-max(t,s)}`. Schatten Hölder consequently bounds each length-`l` cycle by `Tr K^l`. For the lengths needed here,

\[
\operatorname{Tr}K=1,\qquad
\operatorname{Tr}K^2=\frac12,\qquad
\operatorname{Tr}K^3=\frac13,\qquad
\operatorname{Tr}K^4=\frac{11}{48}.
\]

These constants follow directly by ordering the integration variables. For the cubic trace, all six orders give `1/18`. For the quartic trace, the eight orders with the two largest variables opposite on the cycle give `1/128` each; the sixteen adjacent orders give `1/96` each. The resulting bounds are attained when all rates are equal.

Summing cycle types with their permanent weights gives the sharp pointwise bounds

\[
0\le F_3\le d_3H,\qquad d_3=8+6+\frac43=\frac{46}{3},
\]

\[
0\le F_4\le d_4H,\qquad
d_4=16+24+3+\frac{32}{3}+\frac{11}{4}=\frac{677}{12}.
\tag{9}
\]

A pointwise bound alone does not bound an individual Jacobi projection. The positive kernel in the next step is what makes (9) usable without dropping that projection.

## Positive posterior kernel

For `m≥N`, define

\[
\xi_m(x,y)=
\sum_{|k|=m}\frac{m!}{\prod_i k_i!}
\frac{(4p)_m}{\prod_i(4)_{k_i}}x^ky^k.
\]

This is pointwise nonnegative. It is the Markov kernel obtained by sampling multinomial counts of size `m` from `x`, then a Dirichlet posterior with parameters `4+k_i`. Its eigenvalue on the exact-degree-`n` Jacobi space is

\[
w_n(m)=\frac{m_{[n]}}{(4p+m)_n}\qquad(0\le n\le m).
\tag{10}
\]

For completeness, the posterior moment of a monomial of degree `n` has highest homogeneous part `m_[n]x^k/(4p+m)_n`. The kernel is self-adjoint and preserves every polynomial degree. Orthogonality to lower degrees therefore gives (10). This posterior interpretation and its Jacobi expansion also appear in Griffiths–Spanò, [*n-Kernel Orthogonal Polynomials…*, Proposition 2.1](https://wrap.warwick.ac.uk/id/eprint/35071/1/WRAP_Griffiths_10-07w.pdf).

The finite spectral expansion yields

\[
w_N(m)\|\Pi_NF_p\|^2
\le\iint F_p(x)F_p(y)\xi_m(x,y)\,d\mu_4(x)d\mu_4(y).
\tag{11}
\]

This remains valid for our `L¹` density because the kernel is a finite polynomial. Its individual spectral terms are squares of polynomial moments and hence nonnegative. Pointwise nonnegativity now allows (9) to be inserted on the right side.

The normalized measure `H dμ_4/M_p` is `Dirichlet(2,…,2)`, where

\[
M_p=\frac{\Gamma(4p)}{6^p\Gamma(2p)}.
\]

Writing expectation under two independent such Dirichlet laws as `E_2`, direct monomial integration gives

\[
E_2\xi_m=
\frac{(4p)_m m!}{(2p)_m^2}
[z^m]\left({}_2F_1(2,2;4;z)\right)^p.
\tag{12}
\]

The hypergeometric coefficient is `6(k+1)/[(k+2)(k+3)]≤6/(k+1)`. If `H_j=Σ_(r=1)^j1/r`, the logarithmic generating function and the elementary-symmetric bound for unsigned Stirling numbers imply

\[
[z^m]\left({}_2F_1(2,2;4;z)\right)^p
\le\frac{p6^p}{m+p}H_{m+p-1}^{p-1}.
\tag{13}
\]

Explicitly, `[z^(m+p)](-log(1-z))^p` equals `p!e_(p-1)(1,1/2,…,1/(m+p-1))/(m+p)`, and `e_(p-1)≤H^(p-1)/(p-1)!`.

Combining (8)–(13), and cancelling all gamma constants, gives

\[
R_p(h)\le
\frac{3^p p\,d_p^2}{p!(h-1)h(2h-1)}
\frac{E_p(m)}{w_N(m)}H_{m+p-1}^{p-1},
\]

\[
E_p(m)=\frac{\Gamma(m+4p)\Gamma(m+1)}
{\Gamma(m+2p)^2(m+p)}
\le\exp\left(\frac{p(4p-1)}m\right).
\tag{14}
\]

For the last inequality, pair the factors in the gamma quotient to write

\[
E_p(m)=\frac{m+4p-1}{m+p}
\prod_{j=1}^{2p-1}\frac{m+j+2p-1}{m+j},
\]

then use `log(1+x)≤x`. Inserting (9) into the constant in (14) gives exactly `C_3=3174` and `C_4=1374987/32`.

## Tail endpoint

Choose

\[
m=N(N+4p)-1=h^2-4p^2-1.
\]

Then

\[
-\log w_N(m)
=\sum_{j=0}^{N-1}\log\left(1+\frac{4p+2j}{m-j}\right)
\le\frac{N(N+4p-1)}{m-N+1}=1.
\]

Also `H_(m+p-1)≤1+log(m+p-1)<1+2log h`. This proves (1).

Its logarithmic derivative is negative for `p=3,4` and `h≥3`: the exponential factor decreases, the logarithmic factor contributes `2(p-1)/[h(1+2log h)]`, and the denominator contributes more than `3/h`. Consequently only the first endpoint must be bounded.

At `p=3,h=58`, use `log58<65/16` and

\[
\exp(1+33/3327)<11/4.
\]

Equation (1) is then bounded by

\[
\frac{3174(11/4)(73/8)^2}{57\cdot58\cdot115}
=\frac{1348237}{705280}<2.
\]

At `p=4,h=212`, use `log212<43/8` and

\[
\exp(1+60/44879)<11/4.
\]

The resulting rational bound is

\[
\frac{(1374987/32)(11/4)(47/4)^3}{211\cdot212\cdot423}
=\frac{11136936371}{1099333632}<41/4.
\]

[certificate.py](certificate.py) verifies these rational inequalities, the elementary exponential/logarithmic endpoint bounds, and the cycle constants. It does not sample weights or infer a formula from data.

## Integration boundary

The theorem controls the raw full-space two-current maps. The [exact scalar certificate](../scalar/certificate.json) checks all twenty-three even cubic weights from twelve through fifty-six, with maximum `1239262/875875<2` at weight twelve, and all ninety-six even quartic weights from twenty through two hundred ten, with maximum `174240121771981/17331260596650<41/4` at weight twenty. Together with the analytic tails and odd-weight vanishing, this proves

\[
R_3(h)<2\quad(h\ge12),\qquad
R_4(h)<41/4\quad(h\ge20).
\]

These are the two uniform raw bounds requested by the separate [quadratic correction argument](../correction/README.md), applied with its stated normalization and hypotheses in the [Lee–Yang quartic theorem](../../quartic/lee-yang-theorem.md). The present tail theorem does not silently include the Schur subtraction or assert a positivity result at every filtration degree.
