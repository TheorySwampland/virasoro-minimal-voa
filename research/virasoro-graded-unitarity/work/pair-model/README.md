# Three-particle pair model

Status: the proposed product of the exact positive two-particle weights fails the first three-particle comparison numerically by a large margin relative to the measured sampling uncertainty. A bounded positive connected correction removes most of the discrepancy, but its single free coefficient still fails the weight-eighteen matrix test. These are controlled randomized numerical tests, not interval-arithmetic proofs of unequal integrals. The full graded-positivity problem remains unresolved.

## Model and target

Use the canonical coefficient identification and positive pair weight `K` from [the kernel note](../kernel/README.md). The candidate is

\[
I(f,g)=\int_{\mathbb D^3}f(z)\overline{g(z)}
\prod_{i<j}K(x_{ij})
\prod_i(1-|z_i|^2)^2\frac{dA(z_i)}\pi,
\qquad
x_{ij}=\frac{(1-|z_i|^2)(1-|z_j|^2)}{|z_i-z_j|^2}.
\]

Let

\[
\Delta=\prod_{i<j}(z_i-z_j),\qquad
u=\sum_{i<j}(z_i-z_j)^2,\qquad
v=\prod_i\left(\sum_jz_j-3z_i\right).
\]

The test polynomial is `Δ²` at weight twelve, `Δ²u` at weight fourteen, and the pair `Δ²u³, Δ²v²` at weight eighteen. These are global-conformal lowest vectors. The one normalization `κ` is fixed by `κ I(Δ²,Δ²)=M_12`, where `M` is the corrected Schur-complement dual metric.

The exact targets, obtained using the existing rational Virasoro computation, are

\[
M_{12}=\frac{32902}{12792615},\qquad
M_{14}=\frac{25855}{1985302},\qquad
\frac{M_{14}}{M_{12}}=\frac{23657325}{4672084},
\]

\[
M_{18}=\frac1{113534458125}
\begin{pmatrix}
160627989248&43207235608\\
43207235608&1396962859043
\end{pmatrix}.
\]

The rational matrices, including the exact unweighted product-Bergman matrices, are saved in [exact-target.json](exact-target.json). No old research file was changed in this batch.

## Pair product result

The refined run used twelve independently scrambled Sobol replicates, each with `2^20` points, and normalized each replicate at weight twelve. It obtained

\[
\kappa\simeq0.5316725693,
\qquad
\kappa I_{14}=0.01309117101,
\]

whereas the exact target is `M_14=0.01302320755`.

| Entry | Relative error after weight-twelve normalization | Empirical standard error |
| --- | ---: | ---: |
| Weight 14 | +0.5218642% | 0.0003729 percentage point |
| Weight 18, `u³,u³` | +0.9009490% | 0.0029858 percentage point |
| Weight 18, `u³,v²` | +0.9564747% | 0.0068413 percentage point |
| Weight 18, `v²,v²` | +1.0312462% | 0.0006184 percentage point |

Every refined replicate gave a weight-fourteen error between `+0.52044%` and `+0.52495%`. The initial run, eight independent replicates with `2^17` points, gave `+0.52117%` with standard error `0.00759` percentage point. Thus the refinement preserves the discrepancy while substantially reducing the observed uncertainty. Full summaries are [initial.json](initial.json) and [refined.json](refined.json).

The candidate already has global `sl_2` invariance, because every `x_ij` is invariant under simultaneous disk automorphisms. This invariance fixes descendant norm ratios within each tower, but does not fix the relative norms of distinct lowest vectors. The first missing constraint is precisely the Virasoro/Shapovalov-determined ratio `M_14/M_12` above. No change of the single normalization `κ` can repair that ratio.

## Numerical method

[test_pair.py](test_pair.py) uses the following bounded computation.

* Sample the normalized product Bergman distribution using `|z_i|²=1-(1-r_i)^(1/3)` for uniform `r_i`. The actual integral is the expectation divided by `27`.
* Fix the first common angle to zero, which is allowed for the same-weight products tested here. This leaves five real Sobol coordinates.
* Use the exact unweighted Bergman matrices as control variates. If `a=225/242`, evaluate `I=a³B+E[(∏K-a³)f bar(g)]/27`. The subtracted integrand has much smaller boundary fluctuations.
* Evaluate `K` with a cubic spline of `log K(exp t)` on a 1,501-point grid with `-14≤t≤16`. The table was generated at forty-decimal precision with `mpmath`; it is saved in [weight-table.npz](weight-table.npz). Comparison with direct high-precision evaluations at forty-one additional points gave a maximum relative discrepancy `1.12·10^-10`.
* Below the table use `K(x)=a`; the exact local expansion is `K(x)=a+(1125/2662)x²+O(x³)`, so the omitted term is below `3·10^-13` at this cutoff. Above the table use the explicit `b_0P_3` asymptote; the omitted nonpolynomial terms are negligible compared with the percent-scale discrepancy.

The quoted standard error is the sample standard deviation of the independently scrambled replicate estimates divided by the square root of the replicate count. It measures observed randomized integration uncertainty and is not a deterministic error certificate. The interpolation probe discrepancy is also a sampled accuracy check, not a uniform interval bound. The separation from the exact target is sufficiently large to reject this candidate as a practical research direction, while preserving that distinction.

An exact disk-automorphism reduction, eliminating the common disk position and leaving a three-real-variable integral with a positive series, is recorded in [analytic/README.md](analytic/README.md). It is available if a certified numerical inequality is later required; it was not needed for this bounded test.

## Connected correction

Let `τ_ij=1/(1+x_ij)` be the squared pseudohyperbolic distance. Define

\[
J=\prod_{i<j}(1-\tau_{ij})
=\prod_{i<j}\frac{x_{ij}}{1+x_{ij}}\in[0,1].
\]

The positive connected factor `1+βJ`, for `β≥0`, tends to one when any one point approaches the boundary with the other two fixed. It therefore preserves that pair-cluster limit. Its exact finite response is

\[
\frac{I_f(\beta)/I_{12}(\beta)}{I_f(0)/I_{12}(0)}
=\frac{1+\beta E_f[J]}{1+\beta E_{12}[J]}.
\]

Here `E_f[J]` is the normalized moment against the original pair-product integrand; for an off-diagonal entry it is a signed moment. The measured differences `E_f[J]-E_12[J]` are approximately `-0.007842` at weight fourteen and `-0.01385,-0.01483,-0.01598` for the three weight-eighteen entries. Thus this correction changes all ratios in the required direction.

The simple value `β=2/3` reduces the original errors to `+0.002457%` at weight fourteen and approximately `-0.01984%,-0.02960%,-0.03259%` at weight eighteen. It does not give exact agreement.

Fitting `β` to weight fourteen after the weight-twelve normalization gives

\[
\beta=0.669857\pm0.000476
\]

with the uncertainty interpreted as an empirical standard error. The remaining weight-eighteen residuals are

| Entry | Relative error after fitting weight 12 and 14 | Empirical standard error |
| --- | ---: | ---: |
| `u³,u³` | -0.0241950% | 0.0025060 percentage point |
| `u³,v²` | -0.0342642% | 0.0063912 percentage point |
| `v²,v²` | -0.0376221% | 0.0009651 percentage point |

The last entry alone is separated from zero by about thirty-nine measured standard errors. This supplies strong numerical evidence that the positive one-parameter correction is still insufficient. The fit is an exploratory diagnostic, not a proof of a metric formula. Details are saved in [connected.json](connected.json); the exact response identity and additional geometric interpretation appear in [analytic/README.md](analytic/README.md).

## Reproduction

Run from the repository root:

```sh
uv run --with numpy --with scipy --with mpmath --with sympy --with python-flint python research/virasoro-graded-unitarity/work/pair-model/test_pair.py --log2 20 --replicates 12 --seed 20261125 --output research/virasoro-graded-unitarity/work/pair-model/refined.json
uv run --with numpy --with scipy --with mpmath --with sympy --with python-flint python research/virasoro-graded-unitarity/work/pair-model/test_pair.py --log2 20 --replicates 12 --seed 20261125 --linear 0.6666666666666666 --output research/virasoro-graded-unitarity/work/pair-model/connected.json
```

The script also reports the coefficient fitted to the exact weight-fourteen ratio and propagates each replicate through the weight-eighteen comparison. It regenerates the interpolation table if absent. All jobs have completed.

## Next mechanism

The missing contribution is already visible between the first two distinct three-particle lowest towers; it is not a failure of global-conformal covariance. The positive factor `1+βJ` captures most of the size but leaves a nontrivial multiplicity-space discrepancy. A more constrained next candidate is a connected triangle term built from

\[
\mathcal B_3=\frac{\prod_i(1-|z_i|^2)}
{(1-z_1\bar z_2)(1-z_2\bar z_3)(1-z_3\bar z_1)},
\qquad |\mathcal B_3|^2=J.
\]

Its real part is positive and invariant, and is algebraically independent of `J` on the triangle shape space. An actual construction should derive its coefficient or kernel from the Virasoro Ward identities or a connected three-stress-tensor contribution, then test the entire weight-eighteen matrix. Merely adding enough fitted parameters to match finite data would not advance an all-weight positivity proof.
