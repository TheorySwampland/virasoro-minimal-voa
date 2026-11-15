# Two-color reference comparison

Status: the proposed comparison is strictly positive in the four requested $q=7$ blocks. This is exact finite evidence for the reference inequality, not an all-weight or all-length proof. The result remains subject to independent review.

## Form and basis

Here $q=7$, $m=2$, $c=-68/7$, and

$$
\alpha=\frac{-c}{2m}=\frac{17}{7}.
$$

The candidate is the primal operator inequality

$$
H_{7,p,h}\succeq\left(\frac{17}{7}\right)^p Q_{2,p,h}.
$$

Both forms use the same ordered FNO basis: decreasing mode sequences $\lambda_i\geq2$ with $\lambda_i-\lambda_{i+2}\geq2$. The actual form is

$$
H_{7,p,h}=(-1)^p(D-B^tA^{-1}B),
$$

where $A$ contains **all** shorter-length admissible monomials at the same weight. Thus the comparison uses the actual orthogonal filtration layer, including its complete lower-filtration subtraction.

The positive reference is the [exact colored exterior form](../../cluster-resummation/exterior/README.md), using only

$$
L_{-n}\longmapsto-\sum_{c=1}^2\sum_{i=1}^{n-1}a_{c,-i}b_{c,-(n-i)}.
$$

All creators anticommute, including creators of different colors. The positive magnitude of an exterior basis norm is the product of its mode indices. No fermionic derivation terms are included: this is the linear creation-only reference on the associated-graded quotient. The earlier proof of its exact radical makes the comparison meaningful in every degree; the present computation only tests the displayed four blocks.

## Exact result

| Length $p$ | Weight $h$ | FNO block dimension | Difference inertia |
| --- | --- | --- | --- |
| 3 | 8 | 1 | $(1,0,0)$ |
| 3 | 10 | 3 | $(3,0,0)$ |
| 4 | 12 | 1 | $(1,0,0)$ |
| 4 | 14 | 3 | $(3,0,0)$ |

The inertia lists positive, negative, and zero dimensions of $H-(17/7)^pQ_2$. Every rational congruence pivot is strictly positive. In particular, the two three-dimensional blocks test the complete matrix inequality rather than one selected norm.

At $(p,h)=(3,8)$, the basis is $L_{-4}L_{-2}^2\Omega$, and the exact values are

$$
H=\frac{129844368}{247205},\qquad Q_2=32,
\qquad H-\left(\frac{17}{7}\right)^3Q_2
=\frac{115755856}{1730435}>0.
$$

At $(p,h)=(4,12)$, the basis is $L_{-4}^2L_{-2}^2\Omega$, and

$$
H=\frac{563413453622448}{50677630885},\qquad Q_2=256,
\qquad H-\left(\frac{17}{7}\right)^4Q_2
=\frac{112119209248688}{50677630885}>0.
$$

The complete ordered lower and upper bases, exact matrices, inertias, and positive pivots are saved in [comparison.json](comparison.json). No negative direction occurred, so no negative witness was produced.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/reference-comparison/q7/comparison.py
```

The script computes exactly these four blocks, stopping immediately if a negative direction is found. A negative case would save a rational witness and its exact norm. The recorded run completed all four blocks and returned exit code zero; no process remains running. No earlier $q=5$ or degree-two comparison was recomputed, and no existing source or data file was changed.
