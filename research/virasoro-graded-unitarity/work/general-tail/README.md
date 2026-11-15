# All-degree normal-map bound

Status: explicit uniform-in-weight bounds are obtained for every homogeneous two-current normal map. They require no finite-weight prefix calculation. The cycle constants have an exact Bessel generating function, a sharp factorial bound, and a uniform exponential refinement. The constants depend on the particle degree; this is an all-degree family of operator bounds, not a proof of graded positivity at one fixed central charge for all degrees. The result remains pending independent review.

## Operator convention

Let `Z_p` be the homogeneous degree-`p` part of the Bochner-coordinate fermion Gaussian map. Interpret it as a linear map from the bosonic Gaussian space `Sym^p(D_2)`, with coherent norm kernel `A^p/p!`, to the two-fermion space equipped with the positive magnitude of its negative metric. Let `R_p(h)` be its squared norm on quasiprimary weight `h`. Global `sl_2` equivariance and orthogonality of positive discrete-series towers give

\[
\|Z_p\|_{\mathrm{op}}^2=\sup_{h\ge2p}R_p(h).
\]

Here the operator is understood on the Hilbert direct sum over weights. Odd-weight quasiprimary images vanish, but the estimates below do not need that simplification. For `p=1`, the map is the tangent weighted-Hankel embedding and

\[
\|Z_1\|_{\mathrm{op}}^2=2.
\]

The normalization agrees with the [quartic Volterra functional](../fermion-anchor/volterra/README.md) and the [proved cubic/quartic tail calculation](../volterra-bound/kernel/README.md). No previous finite-weight check is repeated here.

## Exact cycle constant

On `L²(R_+,dt)`, put

\[
K(t,s)=e^{-\max(t,s)},\qquad
d_p=\sum_{\sigma\in\mathfrak S_p}2^{\#\mathrm{cycles}(\sigma)}
\prod_{C\text{ cycle of }\sigma}\operatorname{Tr}K^{|C|}.
\]

The operator is positive trace class, with `Tr K=1`. The [Bessel derivation](bessel/README.md) proves directly from ordered Fredholm minors that

\[
\det(I-zK)=J_0(2\sqrt z),\qquad
\boxed{\quad d_p=p![z^p]J_0(2\sqrt z)^{-2}.\quad}
\tag{1}
\]

The following two all-degree estimates are available:

\[
\boxed{\quad d_p\le\frac{23}{9}p!,\quad}
\tag{2}
\]

\[
\boxed{\quad
d_p<\frac{25}{9}(p+1)p!\left(\frac{25}{36}\right)^p.
\quad}
\tag{3}
\]

The constant in (2) is sharp, attained at degree three. The proof uses log-concavity of the coefficients of the product `∏_j(1-λ_jz)^(-2)`: convolution of the geometric factors preserves nonnegative two-by-two Toeplitz minors. Two exact neighboring ratios locate its maximum. The exponential estimate (3) follows from rational bounds on the first positive zero and derivative of the determinant. Positive rational recurrences and its precise first-zero asymptotic are also recorded in the linked note.

## General Jacobi inequality

The quasiprimary-to-Jacobi isometry and fixed shape density from the earlier proof hold for every `p`. With `N=h-2p`, define

\[
F_p(x)=\int_{\mathbb R_+^p}
\operatorname{per}_2[\min(r_i,r_j)]e^{-\sum_i x_ir_i}\,dr,
\qquad H(x)=\prod_i x_i^{-2},
\]

on the simplex, and let `μ_4=Dirichlet(4,…,4)`. The exact projected norm is

\[
R_p(h)=\frac{18^p}{p!\Gamma(4p)(h-1)h(2h-1)}
\|\Pi_NF_p\|_{L^2(\mu_4)}^2.
\tag{4}
\]

As before, `Π_NF_p` denotes its finite polynomial-moment projection even though `F_p` need not belong to `L²`.

For each cycle in the Laplace integral, factor its normalized kernel through the operators

\[
K_i(t,s)=x_i e^{-x_i\max(t,s)}.
\]

They are unitarily dilated copies of `K`. Cyclic Schatten Hölder bounds a length-`l` cycle by `Tr K^l`. Summing over permutations proves, for every particle degree,

\[
0\le F_p(x)\le d_pH(x).
\tag{5}
\]

Equality holds when the rates `x_i` are all equal, so `d_p` is the optimal constant for this pointwise comparison.

For an integer `m≥N`, the positive Dirichlet posterior kernel has degree-`N` eigenvalue

\[
w_N(m)=\frac{m_{[N]}}{(4p+m)_N}.
\]

Its pointwise nonnegativity permits (5) to be used while retaining the projection in (4). The same monomial calculation as in the established tail proof gives the general inequality

\[
\boxed{\quad
R_p(h)\le
\frac{C_p}{(h-1)h(2h-1)}
\frac{E_p(m)}{w_N(m)}H_{m+p-1}^{p-1},
\qquad C_p=\frac{3^pp\,d_p^2}{p!},
\quad}
\tag{6}
\]

where `H_j=Σ_(r=1)^j1/r` and

\[
E_p(m)=\frac{\Gamma(m+4p)\Gamma(m+1)}
{\Gamma(m+2p)^2(m+p)}
\le\exp\left(\frac{p(4p-1)}m\right).
\tag{7}
\]

All combinatorial and gamma factors in (6) are valid for arbitrary `p`; no cubic or quartic identity is used. The posterior-kernel step is essential: the pointwise bound (5) alone would not control the Jacobi projection.

## Weight-uniform choice

The earlier tail choice made the exponent large near the lowest possible weight when `p` increased. To cover every weight at once, choose instead

\[
m=(h+2p)^2-p+1=(N+4p)^2-p+1.
\tag{8}
\]

This is an integer at least `N`. For `N≥1`,

\[
-\log w_N(m)
\le\frac{N(N+4p-1)}{m-N+1}<1.
\]

For `N=0`, `w_0=1`, so the same bound holds. Moreover

\[
m\ge4p(4p-1),\qquad
E_p(m)\le e^{1/4},\qquad
H_{m+p-1}\le1+2\log(h+2p).
\]

Substitution into (6) proves the explicit estimate

\[
\boxed{\quad
R_p(h)\le
\frac{C_pe^{5/4}\,[1+2\log(h+2p)]^{p-1}}
{(h-1)h(2h-1)}
\quad(h\ge2p,\ p\ge2).
\quad}
\tag{9}
\]

In particular, (9) includes the first weight `h=2p`; there is no exceptional finite prefix. This is a deliberately coarse all-degree estimate. It does not replace the much sharper already proved cubic and quartic constants.

## Explicit normal-map bound

For `p≥2,h≥2p`, the denominator in (9) is at least `h³` and `h+2p≤2h`. Elementary maximization gives

\[
\sup_{h\ge2p}\frac{[1+2\log(2h)]^{p-1}}{h^3}
\le8e^{3/2}\left(\frac{2(p-1)}{3e}\right)^{p-1},
\]

where only the region with a positive bracket is used. Consequently

\[
\boxed{\quad
\|Z_p\|_{\mathrm{op}}^2\le M_p,
\qquad
M_p=8e^{11/4}\frac{3^pp\,d_p^2}{p!}
\left(\frac{2(p-1)}{3e}\right)^{p-1}
\quad(p\ge2),\qquad M_1=2.
\quad}
\tag{10}
\]

This is one explicit all-degree family of finite constants. It is uniform over the entire conformal-weight spectrum at each degree. Its derivation is analytic and requires neither a growing finite-weight certificate nor a fitted monotonicity claim.

For a simple majorant suitable for formal composition, (2), `((p-1)/e)^(p-1)≤(p-1)!`, and `e^(11/4)<16` give

\[
\boxed{\quad M_p\le2560\,2^{p-1}(p!)^2\qquad(p\ge2).\quad}
\tag{10a}
\]

The coefficient before this rounding is `67712/27<2560`. The already proved [quadratic normal-map formula](../fermion-anchor/sector-bound.md) gives the exact squared operator norm `24/5`, in the present `Tr` metric convention. Thus the coarse degree-two bound may be replaced, and one may use the sequence `M_1=2`, `M_2=24/5`, and (10a) for every higher degree.

For example, the normalized composition constants

\[
g_m^2=\frac{M_{m+1}}{2(m+1)!}
\]

obey the all-degree estimate `g_m²≤128^m m!`. At `m=1`, this follows from `M_2=24/5`. For `m≥2`, (10a) reduces it to `1280(m+1)≤64^m`, which holds at `m=2` and is preserved by induction. This is a finite-degree formal majorant and does not assert convergence of an infinite power series.

## Growth and constructive limit

The sharp bound (2) immediately gives a factorial expression for `M_p`. The exponential refinement (3) gives the more informative estimate

\[
M_p\le\frac{2500}{27}e^{11/4}
(p+1)^2\left(\frac{625}{648}\right)^p(p!)^2
\qquad(p\ge2).
\tag{11}
\]

To obtain (11), substitute (3) into (10) and use `((p-1)/e)^(p-1)≤(p-1)!`. Stirling's inequality improves the right side by a factor `1/sqrt(2π(p-1))` if desired. The exact first-zero asymptotic in the Bessel note shows that the particular bound (10) has order

\[
M_p=O\!\left(p^{3/2}\left(\frac2{\rho^2}\right)^p(p!)^2\right),
\qquad \rho=j_{0,1}^2/4.
\]

This describes the growth of the explicit bounding constants, not an asymptotic equality for the actual operator norms.

The estimates supply finite uniform constants for every finite collection of coherent-kernel blocks. They can therefore enter a constructive central-charge threshold at each finite filtration degree: kernel products and their symmetric-Fock normalization factors involve only finitely many `M_j`. They do not give a central-charge threshold independent of the filtration degree. In particular, the factorial growth in (11) does not by itself establish convergence of an infinite coherent-kernel majorant or positivity for fixed `q=5` at all lengths.

The remaining all-length issue is thus separate from weight uniformity. The normal maps are bounded at every degree by (10), while an all-length positivity construction still needs a sign mechanism or a sufficiently strong degree-uniform comparison.
