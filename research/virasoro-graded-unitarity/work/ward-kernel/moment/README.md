# Mixed moment condition

Status: a necessary condition for a positive local scalar measure was tested exactly for the Yang–Lee three-particle metric. Every tested matrix is positive definite. No local-measure obstruction was found in this range; no representing measure has been constructed.

## Condition

Let `M` be the corrected dual metric on the canonical ideal

\[
\mathcal I_3=\Delta(z)^2\operatorname{Sym}_3,
\qquad \Delta(z)=\prod_{i<j}(z_i-z_j).
\]

Write `e_1,e_2,e_3` for the elementary symmetric polynomials, and assign their ordinary polynomial degrees `1,2,3`. Suppose that one positive scalar measure `μ` represents all these metrics through

\[
M(\Delta^2P,\Delta^2Q)
=\int P(z)\overline{Q(z)}\,d\mu(z).
\tag{1}
\]

Here the factor `|Δ|⁴`, any proposed density, and a background area measure have been absorbed into `μ`. The necessary condition applies even to singular positive measures and does not assume a product density.

For arbitrary symmetric holomorphic polynomials `P_i,Q_i`, put `F_i=P_i\overline{Q_i}`. Then

\[
N_{ij}=M(\Delta^2P_iQ_j,\Delta^2P_jQ_i)
=\int F_i\overline{F_j}\,d\mu
\tag{2}
\]

must be positive semidefinite. This is stronger than positivity of `M` on holomorphic polynomials: (2) tests squares of nonholomorphic polynomials. It is precisely a partial-transposed multiplication Gram matrix, so ordinary holomorphic positivity alone does not imply it.

The existing metric makes different total holomorphic degrees orthogonal. Therefore it is natural to group the `F_i` by rotation charge

\[
q=\deg P_i-\deg Q_i.
\]

Different charges are orthogonal in (2). If a representing measure exists, averaging it under common rotations preserves (1), so this decomposition imposes no additional assumption on existence.

## Exact computation

The test space consists of every monomial

\[
F_{\alpha,\beta}=e_1^{\alpha_1}e_2^{\alpha_2}e_3^{\alpha_3}
\overline{e_1^{\beta_1}e_2^{\beta_2}e_3^{\beta_3}}
\]

with

\[
|\alpha|_w+|\beta|_w\le12,
\qquad |\alpha|_w=\alpha_1+2\alpha_2+3\alpha_3.
\]

Thus the largest holomorphic degree entering a matrix coefficient is twelve, corresponding to conformal weight `h≤24` after multiplying by `Δ²`.

At each weight the script constructs the rational Shapovalov matrix on the FNO basis of lengths at most three. The negative of the bottom-right block of its inverse is the corrected dual metric in canonical coefficient coordinates. Coefficients of `Δ²e^α` at the FNO mode monomials transform this matrix into elementary-symmetric coordinates. Every subsequent mixed-moment entry and congruence pivot is computed with exact rational arithmetic.

| Rotation charge | Matrix dimension | Exact result |
| --- | ---: | --- |
| 0 | 105 | Positive definite |
| 1 | 76 | Positive definite |
| 2 | 96 | Positive definite |
| 3 | 70 | Positive definite |
| 4 | 87 | Positive definite |
| 5 | 58 | Positive definite |
| 6 | 71 | Positive definite |
| 7 | 42 | Positive definite |
| 8 | 50 | Positive definite |
| 9 | 26 | Positive definite |
| 10 | 30 | Positive definite |
| 11 | 16 | Positive definite |
| 12 | 19 | Positive definite |

Negative-charge blocks are conjugates of the corresponding positive-charge blocks and have the same inertia. These blocks together cover a 1,387-dimensional nonholomorphic test space. The output is saved in [degree-twelve.json](degree-twelve.json). The earlier degree-eight run is saved in [degree-eight.json](degree-eight.json).

## Disk support condition

For a measure supported on the closed tridisk, `|e_3|=|z_1z_2z_3|≤1`. Therefore the additional localizing matrix

\[
N^{(3)}_{ij}=
M(\Delta^2P_iQ_j,\Delta^2P_jQ_i)
-M(\Delta^2e_3P_iQ_j,\Delta^2e_3P_jQ_i)
\tag{3}
\]

must be positive semidefinite. Equation (3) represents the integral of `F_i\overline{F_j}(1-|e_3|²)`.

This condition was checked for the same monomial prescription with total nonholomorphic degree at most eight. Every rotation-charge block is positive definite. Their dimensions for charges zero through eight are `31,21,28,17,23,12,15,8,10`; the maximal conformal weight needed is twenty-three. The results are saved in [disk-e3.json](disk-e3.json). This is only one necessary support condition and does not characterize tridisk support.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint --with sympy python research/virasoro-graded-unitarity/work/ward-kernel/moment/check.py --degree 12 --output research/virasoro-graded-unitarity/work/ward-kernel/moment/degree-twelve.json
uv run --with python-flint --with sympy python research/virasoro-graded-unitarity/work/ward-kernel/moment/check.py --degree 8 --localize e3 --output research/virasoro-graded-unitarity/work/ward-kernel/moment/disk-e3.json
```

The script [check.py](check.py) performs exact rational congruence elimination. If a negative pivot appears, it also returns the associated rational polynomial coefficient vector as a witness. No negative or zero pivot appeared in the recorded runs. All jobs have completed.

These tests leave open the possibility of a positive scalar density, even though the earlier pair-product ansatz failed. An all-degree argument for (2), together with appropriate support and moment-growth conditions, would be needed before a moment-representation theorem could be applied. The present finite calculation does not supply such an argument.
