# Parameter-seven even quartic split

Status: exact new quasiprimary calculations at weights $24,26,28$ prove the required quartic sign at those weights and resolve the surviving double-pair line and its coupling numerically in a fixed oscillator normalization. They complete the finite prefix of the [all-weight parameter-seven theorem](../q7-even-sector/theorem.md). The structural observables below are exact finite data, not an all-weight fit. The result remains subject to independent review.

The [existing full scan](../computation/certificate.json) already covers $q=7$ through weight $22$ and was not rerun. The [odd-weight theorem](../q7-recoupling/README.md) covers the intervening odd quasiprimary weights. The new weights are exactly the remaining even prefix below the current analytic double-pair-kernel threshold $h=30$; no larger scan was launched.

## Canonical space

At $c=-68/7$, compute the kernel of $L_1$ in the universal length-at-most-four PBW space. Order the quasiprimary basis by length. Constant lower-length changes then put the Gram blocks in Bochner normalization: the cubic/quadratic $c^2$ cross term, quartic/cubic $c^3$ cross term, and quartic/quadratic $c^2$ cross term vanish. The leading oscillator forms are nondegenerate, so these conditions determine the corresponding quasiprimary lifts uniquely.

Let $A$ be the positive quartic oscillator matrix. For a quartic symbol $v$, its oscillator-dual polynomial is obtained from its PBW coefficients by multiplying each monomial by

$$
\prod_n m_n!\left(\frac{n^3-n}{12}\right)^{m_n}
$$

and summing distinct permutations of the mode exponents $n_i-2$. The resulting polynomial $f_v$ is symmetric and translation invariant. Define the two evaluation functionals

$$
e_{31}(v)=f_v(0,0,0,1),\qquad
e_{22}(v)=f_v(0,0,1,1).
$$

Translation invariance and homogeneity imply that $e_{31}=0$ is precisely vanishing on a triple diagonal. Thus the actual quartic cluster symbol space is

$$
\mathcal C=\ker e_{31}.
$$

At even excitation degree, $e_{22}$ can survive on $\mathcal C$. Let $C$ be the saved matrix whose columns span $\mathcal C$, and put

$$
A_C=C^tAC,\qquad f=C^te_{22},\qquad
w=A_C^{-1}f,\qquad s=w^tA_Cw>0.
$$

Then $w$ is the canonical oscillator-Riesz representative of the double-pair restriction. A basis $K$ for $\ker f^t$ gives the oscillator-orthogonal splitting into the double-pair line and its kernel:

$$
K^tA_Cw=0.
$$

This fixes the normalization independently of the target Gram form. The records use rational $w$ and report normalized line quantities after division by $s$, avoiding an unnecessary square root.

## Target form and radical

Remove the nondegenerate quadratic and cubic quasiprimary blocks from the full Gram matrix by exact Schur complementation. Denote the resulting quartic matrix by $T$, and its cluster restriction by $T_C=C^tTC$.

At all three new weights, exact arithmetic gives

$$
T A^{-1}e_{31}=0,
$$

and $T_C$ is positive definite. The one-dimensional universal kernel is genuine. The singular vector

$$
v_6=L_{-2}^3\Omega-\frac{11}{7}L_{-4}L_{-2}\Omega
-\frac17L_{-3}^2\Omega-\frac{38}{49}L_{-6}\Omega
$$

at $c=-68/7$ supplies, at weight $h$, the quasiprimary projection of $L_{-(h-6)}v_6$. Its leading quartic symbol is the symmetric lowest triple channel, exactly the oscillator-Riesz line of $e_{31}$. It is nonzero: modulo translation its leading polynomial is a nonzero multiple of $\sum_i x_i^{h-8}$, which is nonzero on $\sum_i x_i=0$, for example at $(1,1,1,-3)$ for these even exponents. The vector lies in the full singular ideal. Since the calculated restricted kernel has dimension one, it is precisely the kernel removed by the simple quotient.

The lower quasiprimary form has inertia $(1,4,0)$ at each new weight. The quartic universal Schur inertias and quotient dimensions are:

| Weight | Universal quartic dimension | Quartic Schur inertia | Cluster dimension |
| --- | --- | --- | --- |
| 24 | 10 | $(9,0,1)$ | 9 |
| 26 | 12 | $(11,0,1)$ | 11 |
| 28 | 14 | $(13,0,1)$ | 13 |

The entries list positive, negative, and zero dimensions. Exact positive elimination pivots for $T_C$ are included in [split.jsonl](split.jsonl). This proves the new quartic sign in the simple VOA at each displayed quasiprimary weight, with translation descendants preserving it.

## Double-pair observable

Set $A_K=K^tA_CK$, $T_K=K^tT_CK$, and $b=K^tT_Cw$. The normalized line Rayleigh quotient, oscillator-dual cross norm, and actual one-dimensional Schur value are

$$
d=\frac{w^tT_Cw}{s},\qquad
u=\frac{b^tA_K^{-1}b}{s},\qquad
\sigma=d-\frac{b^tT_K^{-1}b}{s}.
$$

The following decimals are illustrative summaries of exact rational values retained in the data. The integer intervals for the lowest kernel eigenvalue are certified by exact inertia of $T_K-mA_K$.

| Weight | Kernel minimum relative to $A_K$ | $d$ | $\nu$ | $\sigma$ | Positive cubic correction on line |
| --- | --- | --- | --- | --- | --- |
| 24 | $[3249,3250)$ | 2612.321309 | 9798.493079 | 2609.475933 | 0.332202 |
| 26 | $[3270,3271)$ | 2627.031132 | 6109.936053 | 2625.303037 | 0.203017 |
| 28 | $[3284,3285)$ | 2636.992496 | 3889.722393 | 2635.917912 | 0.128015 |

The positive cubic correction is measured in the fixed Bochner lift, after first removing the quadratic line. It is small in these examples. The substantial positive norm therefore comes from the retained raw quartic contributions; it is not explained by a large cubic Schur correction. The line coupling to its kernel is also small compared with the diagonal. These observations motivate keeping positive four- and eight-current sectors in an analytic lower bound.

No rational formula or asymptotic equality is inferred from these three values. In particular, a positive line diagonal alone would not prove positivity of the coupled block; the cross term must be bounded or eliminated as in the displayed Schur expression.

## Artifact

[split.py](split.py) records the oscillator and target matrices, both evaluation functionals, the cluster and double-pair coordinates, exact line quantities, and the canonical raw and fully filtration-orthogonal PBW representatives of the line. These PBW vectors are intended for the coordinated fermion-sector and quasiprimary-OPE calculations.

[export_channel.py](export_channel.py) additionally extracts the full-space double-pair Riesz line before triple-cluster projection and the triple-ground Riesz line. The resulting [channel.json](channel.json) includes their exact oscillator norms and overlap and checks the identity

$$
v_{\mathrm{cluster}}=v_{\mathrm{double}}
-\frac{\langle v_{\mathrm{triple}},v_{\mathrm{double}}\rangle_A}
{\|v_{\mathrm{triple}}\|_A^2}v_{\mathrm{triple}}.
$$

This export uses only the saved matrices and does not repeat a Gram calculation.

The [certificate](certificate.json) reports successful exact checks and the data hash. It certifies only these requested new weights. The [separate analytic mixed-functional argument](../q7-even-sector/README.md) handles the infinite range; its conclusion is not inferred from these finite data.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/q7-even-finite/split.py --weight 24 26 28
uv run --with sympy python research/virasoro-graded-unitarity/work/q7-even-finite/export_channel.py
```

To add a separately justified new weight while preserving completed records, use `--append`; duplicate weights are rejected. No additional weight is needed by the present finite-prefix task. Both execution sessions completed with exit code zero, and no process remains running.
