# Quartic anchor route

Status: an exact all-weight comparison reduces Yang–Lee degree-four positivity to a uniform bound at $c=-2$. The [odd quasiprimary theorem](odd-weight.md) is proved; the required even-weight bound remains open. The odd result also extends to odd model parameters $q\ge11$. Exact calculations at two representative weights supply explicit vectors for the remaining fermion-sector analysis. This batch does not establish degree-four positivity at every weight and does not extend the earlier determinant cutoff.

## Structural reduction

The [anchor comparison](comparison/README.md) proves an operator identity for the quartic Gram polynomial and its joint block with the length-two quasiprimary. With

$$
a=\frac{t(t+1)}6,\qquad b=\frac{t(t-2)}3,\qquad R=t(t-2)(t+1),
$$

the joint even block obeys

$$
\mathcal G(-t)=a\mathcal G(-2)+b\mathcal G(1)
+\operatorname{diag}\bigl(0,R[(t+1)I-B_4]\bigr).
$$

Every lower or mixed term of degree at most two is reproduced exactly by the two anchors. Ordinary unitarity supplies $\mathcal G(1)\succeq0$. On the Yang–Lee cluster sector $\Delta^2\operatorname{Sym}^4D_2$, the quartic pair coefficient satisfies $B_4\preceq87/35$. At $t=22/5$, the explicit remainder is strictly positive because $t+1-87/35=102/35$.

Thus positivity of the **joint** even anchor at $c=-2$ would imply the required sign after subtracting length two. The established negative cubic layer only adds a positive correction when it is subsequently removed. Raw quartic positivity alone is not sufficient, because it does not control the length-two Schur subtraction.

The Schur version permits a weaker target. If $Q(c)$ denotes the quartic block after subtracting length two and the reference metric is the leading quartic oscillator form, then the exact identity implies that a uniform bound

$$
Q(-2)\succeq-\eta I,
\qquad \eta<\frac{7344}{175}\approx41.9657,
$$

would already suffice. In particular, proving $Q(-2)\succeq-40I$ is enough; strict positivity of the anchor is stronger than necessary.

## Representative calculation

The script [anchor.py](anchor.py) treats weights twenty and twenty-four. These are the first nonzero quartic cluster and the first two-dimensional quartic cluster quasiprimary space. It constructs a $c$-independent basis by the following exact procedure:

* Compute the kernel of $L_1$ in universal PBW words of length at most four.
* Order the resulting quasiprimary basis by length.
* Subtract constant lower-length combinations to kill the highest possible power of $c$ in each mixed block: first the cubic/quadratic $c^2$ term, then the quartic/cubic $c^3$ term and quartic/quadratic $c^2$ term.
* Select the quartic top symbols whose oscillator-dual symmetric polynomial vanishes when $z_1=z_2$. Symmetry imposes every pair diagonal, so this is precisely divisibility by $\Delta^2$.
* Evaluate the raw quartic block, its joint block with the length-two quasiprimary, and the corresponding quadratic Schur complement at $c=-2,-22/5,1$.

The leading orthogonality conditions determine the same quasiprimary lift as the formal Bochner construction: any two such $c$-independent lifts differ by lower quasiprimary vectors, and the nondegenerate leading oscillator blocks force those differences to vanish. Lower-length changes preserve the quartic top symbols used for clustering.

For a PBW monomial with mode indices $k_i+2$, the oscillator-dual polynomial coefficient uses the diagonal norm

$$
\prod_k m_k!\left(\frac{(k+1)(k+2)(k+3)}{12}\right)^{m_k},
$$

where $m_k$ is the multiplicity of $k$. The saved cluster equations therefore use the fixed oscillator identification, not an arbitrary coordinate change chosen to improve the sign.

Every inertia calculation uses rational congruence elimination. At $c=-2$ the results are:

| Weight | Quartic cluster dimension | Raw inertia | Joint even inertia | Quadratic Schur inertia |
| --- | --- | --- | --- | --- |
| 20 | 1 | $(1,0,0)$ | $(2,0,0)$ | $(1,0,0)$ |
| 24 | 2 | $(2,0,0)$ | $(3,0,0)$ | $(2,0,0)$ |

The entries list positive, negative, and zero dimensions. Relative to the leading quartic oscillator form, the quadratic-Schur eigenvalues are approximately $6.46621347$ at weight twenty and $7.10457678,11.41113585$ at weight twenty-four. The positivity statements are exact; only these illustrative eigenvalue displays are numerical. The corresponding blocks at $c=-22/5$ and $c=1$ are also positive definite in both examples.

These observations support the anchor mechanism but do not prove a uniform bound at every weight. The complete exact matrices and basis changes are retained in [anchor.jsonl](anchor.jsonl).

## Fermion handoff

[export_lift.py](export_lift.py) converts the saved basis data into explicit decreasing PBW words. Its output [fermion-lift.json](fermion-lift.json) contains the lower quadratic vector, the raw quartic cluster lifts, the lifts orthogonal to the quadratic line at $c=-2$, and the reference oscillator Gram matrix.

These vectors isolate the required negative-sector estimate in a symplectic-fermion realization. The relevant candidate is a bound on the negative two- and six-fermion components of the quadratic-orthogonal quartic lift. A pure-fermion-number identification is stronger than needed and should not be assumed: the separate fermion route has already found lower-number contamination in a hard-core quadratic quasiprimary.

## Rank-one functional

The two-fermion component can be extracted without expanding the full fermion state. In the normalization

$$
L_{-n}\Omega=-\sum_{i+j=n}a_{-i}b_{-j}\Omega,
\qquad [L_{-n},a_{-i}]=i a_{-(i+n)},
$$

and similarly for $b$, the coefficient of $a_{-1}b_{-(h-1)}\Omega$ in a PBW word $\lambda=(n_1,\ldots,n_r)$ is exactly

$$
\ell(\lambda)=-\prod_{j=1}^{r-1}\left(\sum_{k=j+1}^r n_k-1\right).
$$

Every left mode must act on the $b$ oscillator to leave the $a$ index equal to one. Creation of an additional pair cannot contribute to the two-fermion sector, so this argument accounts for every term.

For an even-weight quasiprimary, the two-fermion component is a multiple of the unique bilinear quasiprimary. If its extreme coefficient is $\ell$, the coefficient at $a_{-j}b_{-(h-j)}$ is

$$
(-1)^{j-1}\frac{(h-1)!}{j!(h-j)!}\ell.
$$

The $L_1$ recurrence proves this formula. Its positive magnitude of the fermion-sector norm is

$$
\sum_{j=1}^{h-1}j(h-j)
\left(\frac{(h-1)!}{j!(h-j)!}\right)^2\ell^2
=\binom{2h-2}{h-2}\ell^2,
$$

by Vandermonde summation. The actual two-fermion contribution has negative sign.

Thus, if $A_4$ is the full quartic quasiprimary oscillator matrix and $\ell_{\mathrm{adj}}$ is the row of extreme coefficients after subtracting the quadratic line at $c=-2$, the only possible nonzero relative eigenvalue of the negative two-fermion magnitude is

$$
\binom{2h-2}{h-2}\ell_{\mathrm{adj}}A_4^{-1}\ell_{\mathrm{adj}}^t.
$$

The script [two_fermion.py](two_fermion.py) evaluates this formula on the **full** quartic quasiprimary spaces at the same two existing weights. It finds approximately $10.11624928$ in dimension seven at weight twenty and $5.12186545$ in dimension ten at weight twenty-four. On the cluster subspaces these reduce to approximately $0.00171942$ and $0.00734987$. The exact values, functional rows, and oscillator matrices are retained in [two-fermion.json](two-fermion.json). These are finite evidence; they do not imply monotonicity or a uniform bound in weight.

The [fermion-sector argument](../fermion-anchor/sector-bound.md) derives a uniform six-fermion bound $216/7$. Combining it with the anchor threshold leaves the specific two-fermion target $\eta_2<1944/175\approx11.1086$. The full-space values above suggest that the remaining rank-one estimate may be approachable without using all of the cluster restriction. An all-weight estimate, including the quadratic subtraction, is still required.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/quartic/anchor.py --weight 20 24
uv run --with sympy python research/virasoro-graded-unitarity/work/quartic/export_lift.py
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/quartic/two_fermion.py
```

The calculation uses exact rational and rational-polynomial arithmetic. The bounded run completed successfully; no process remains running. The [comparison note](comparison/README.md) gives the all-weight algebraic identities and states their remaining anchor and top-symbol quotient dependencies explicitly.
