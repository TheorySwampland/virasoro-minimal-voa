# Ward equation for the polynomial metric

Status: an exact nonlocal boundary-energy hierarchy is derived below from the Yang–Lee null field. Its local-density version necessarily contains a weighted holomorphic projection. The two-particle density satisfies an explicit sixth-order differential equation, but its factorization is not a product of positive Green resolvents. These results identify an operator target and a precise obstruction to a direct local maximum-principle argument; they do not select the positive Riccati branch at every length.

## Canonical map

Write

\[
\mathcal I_p=\Delta(z)^2\mathbb C[z_1,\ldots,z_p]^{\mathfrak S_p},
\qquad
M_{p,h}=H_{p,h}^{-1},\qquad
H_{p,h}=(-1)^pS|_{W_{p,h}}.
\]

Thus `M` is the corrected dual metric in the fixed coefficient coordinates. All statements involving inverses are made where the filtration restrictions are nondegenerate. No positivity assumption is needed for the algebraic identity below; positivity is needed when interpreting it as a sum of nonnegative terms.

Reuse the [length-preserving action and Riccati reduction](../energy/spectral-reduction.md). The transpose of the positive Virasoro mode is the explicit first-order differential operator

\[
D_n=\sum_{i=1}^p\left(z_i^{n+1}\partial_i+2(n+1)z_i^n\right),
\qquad n\geq-1.
\]

It raises the weight by `n`. The transpose of multiplication by the creation generator `x_n`, for `n≥2`, is

\[
r_nf=[z_p^{n-2}]f(z_1,\ldots,z_p).
\]

There is no particle-number factor in this formula: the coefficient definition evaluates a functional on an ordered product of generators. Symmetry follows after taking the associated graded. Since `f` is divisible by `Δ_p²`, every coefficient `r_nf` is divisible by `Δ_(p-1)²`.

## Exact boundary-energy hierarchy

Let `D_n†` be the adjoint from weight `h` to `h-n` for the metric `M_p`. The zero mode of the null field `:TT:-(3/10)∂²T` implies

\[
\boxed{\quad
k_h M_{p,h}(f,g)
+\sum_{n\geq1}M_{p,h-n}(D_n^\dagger f,D_n^\dagger g)
=\sum_{n\geq2}M_{p-1,h-n}(r_nf,r_ng),
\qquad k_h=\frac12h\left(h+\frac15\right).
\quad}
\tag{1}
\]

All sums are finite on a homogeneous polynomial. This is an exact equation for the actual Shapovalov metric, not a model assumption.

For the matrix derivation, let `A_n` be the state-space length-preserving map and `E_n` multiplication by `x_n`. Then `D_n=A_n*`, `r_n=E_n*`, and

\[
D_n^\dagger=H_{p,h-n}A_nM_{p,h}.
\]

Multiplying the previously derived equation `HRH-k_hH-T=0` on both sides by `M=H^{-1}` gives

\[
R=k_hM+MTM,
\]

where

\[
R=\sum_{n\ge2}E_nM_{p-1,h-n}E_n^*,\qquad
T=\sum_{n\ge1}A_n^*H_{p,h-n}A_n.
\]

This is precisely (1). In particular, no new sign conclusion has been inserted into the identity.

Suppose the preceding-length dual metric has a rotation-invariant positive measure `dμ_(p-1)` on `D^(p-1)`. Parseval in the last variable identifies the right side with a Hardy boundary form:

\[
\boxed{\quad
\sum_{n\ge2}M_{p-1,h-n}(r_nf,r_ng)
=\int_{\mathbb D^{p-1}}\int_0^{2\pi}
f(z,e^{i\theta})\overline{g(z,e^{i\theta})}
\frac{d\theta}{2\pi}\,d\mu_{p-1}(z).
\quad}
\tag{2}
\]

This gives a concrete boundary source for each new layer. If `M_p` is positive, (1) yields the operator inequality `0<M_p≤R/k_h`. At the first possible weight `h=p(p+1)`, all lower same-length spaces vanish and (1) reduces to `M_p=R/k_h`, providing an immediate positive boundary representation there. At later weights the unknown adjoints reintroduce the quadratic Riccati term.

## Why the density equation is nonlocal

Suppose a local candidate has

\[
M_p(f,g)=\int_{\mathbb D^p}f\overline g\,w_p(z,\bar z)\,dV,
\qquad
w_p=W_p\prod_i(1-|z_i|^2)^2.
\]

Assume enough regularity and vanishing boundary flux to justify integration by parts; a singular density requires these conditions to be checked. Let `Π_w` be orthogonal projection from `L²(w_p)` to the holomorphic ideal `I_p`. The adjoint of the fixed Ward vector field is

\[
\boxed{\quad
D_n^\dagger f=\Pi_w\left[
\sum_i\left((n+1)\bar z_i^n
-\bar z_i^{n+1}\partial_{\bar z_i}\log w_p\right)f
\right].\quad}
\tag{3}
\]

The coefficient `n+1` results from differentiating `z_i^(n+1)` and combining it with the weight-two term `2(n+1)z_i^n`. The bracket is generally not holomorphic, so omitting `Π_w` changes the operator.

Substitution into (1) gives the exact candidate-density equation

\[
k_h\langle f,g\rangle_w
+\sum_{n\ge1}\langle\Pi_w(\ell_n f),\Pi_w(\ell_n g)\rangle_w
=\langle f,g\rangle_{\mathrm{Hardy}(\mu_{p-1})},
\tag{4}
\]

where `ℓ_n` is the antiholomorphic multiplier in (3). Both `Π_w` and `ℓ_n` depend on the unknown density. Thus the null-field relation produces a nonlinear nonlocal equation, rather than a closed linear differential equation in pair distances. Formula (4) is a concrete alternative construction target: a positive solution satisfying the remaining Virasoro Ward relations would select the positive Riccati branch.

The projection obstruction appears before any particle interaction. On the one-particle Bergman space with measure `(1-|z|²)²dA/π`, the monomial norm is `2/[(k+1)(k+2)(k+3)]`, and direct adjointness gives

\[
D_n^\dagger z^k
=\frac{(k+n+2)(k-n+1)(k-n+2)(k-n+3)}
{(k+1)(k+2)(k+3)}z^{k-n},\qquad k\ge n.
\]

For `k<n` the result is zero. In particular,

\[
D_1^\dagger=\partial_z,\qquad
D_2^\dagger=\partial_z^2\frac{N+4}{(N+2)(N+3)},\qquad N=z\partial_z.
\tag{5}
\]

The last expression is a rational function of the degree operator. Its coefficient on `z^k` is not a polynomial in `k`, so it cannot be a finite-order differential operator with polynomial coefficients and the prescribed weight shift. A special aggregate of Ward operators might still admit a local equation, as it does in the two-particle Casimir calculation, but locality cannot be assumed mode by mode.

## Two-particle differential equation

The [two-particle density](../kernel/README.md) does have an exact local equation. Put `F(x)=x²K(x)` and

\[
\mathcal L=\partial_x[x(x+1)\partial_x],\qquad
P(t)=(t-12)(t^2+4t-60/11),\qquad a=225/242.
\]

Then

\[
P(\mathcal L)F=0\quad(x>0),\qquad
F(0)=F'(0)=0,\qquad F''(0)=2a.
\tag{6}
\]

Its unique solution analytic at zero is the known combination of three Legendre functions. The source of the Casimir resolvent is a logarithmic boundary term at `x=0`; it is not an ordinary positive bulk Green function. With `x=(cosh r-1)/2`, the operator becomes the radial hyperbolic Laplacian `∂_r²+coth(r)∂_r`. Its `L²` spectrum is `(-∞,-1/4]`, and the root `-2-sqrt(104/11)` of `P` lies inside that spectrum. Consequently this factor has no coercive positive-resolvent interpretation. The resulting sixth-order equation is elliptic away from zero, but no second-order maximum principle applies to its product. The explicit positive Legendre combination succeeds through its special boundary coefficients.

The full derivation, including the source term and precise regular-singular boundary data, is in [pair-ode/README.md](pair-ode/README.md). Equation (6) is reconstructed from the already known two-particle metric, rather than independently derived as a Virasoro Ward equation. It explains why that construction is not automatically a positive Green-kernel prescription at higher length.

## Local measure test

A positive scalar density is a stronger requirement than positivity of the holomorphic metric. Set `dν_p=|Δ|⁴dμ_p`. For arbitrary symmetric holomorphic polynomials `P_i,Q_i`, positivity of `dν_p` requires

\[
N_{ij}=M_p(\Delta^2P_iQ_j,\Delta^2P_jQ_i)\ge0
\tag{7}
\]

as a matrix, because it is the moment Gram matrix of the nonholomorphic functions `P_i bar(Q_i)`. Holomorphic positivity alone does not imply these partial-transposed moment inequalities. A negative principal minor would rule out every positive local scalar measure in the canonical coordinates while leaving graded positivity itself possible.

The separate exact test and its scope are recorded in [moment/README.md](moment/README.md). For `p=3`, every rotation-charge block in the nonholomorphic monomial space of total degree at most twelve is positive definite over the rationals; the largest block is `105×105`, and the metric weights used are at most twenty-four. The additional disk-support localizer `1-|e_3|²` also passes through nonholomorphic test degree eight. Thus no local-measure obstruction was found in this bounded test. These finite inequalities do not construct a measure or prove their all-degree counterparts.

## Remaining target

The concrete operator problem is now (4), with the Hardy source (2), together with the nonzero Virasoro Ward modes. The known half-Witt action determines the differential fields, but the unknown weighted projection carries the connected higher-particle information. An argument proving complete positivity or a suitable comparison inequality for this projection could select the positive Riccati solution. Neither the zero-mode identity alone nor a product of positive pair Green functions presently supplies that argument. No further fitting of scalar densities was performed in this batch.
