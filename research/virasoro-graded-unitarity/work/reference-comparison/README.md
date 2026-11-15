# Exterior-reference comparison

This batch tests and develops the candidate comparison

$$
H_{q,p,h}\succeq\alpha^pQ_{m,p,h},\qquad
q=2m+3,\qquad\alpha=-\frac{c_q}{2m}=3-\frac4q.
$$

Here $H$ is the corrected **primal contravariant** metric on the length-$p$ associated-graded quotient, obtained by Schur complementation against every shorter length at the same weight. The positive form $Q_m$ is the [exact colored exterior reference](../cluster-resummation/exterior/README.md). This comparison is stronger than graded positivity, but its all-weight, all-length validity remains unproved. The results below await independent review.

## Exact convention

In the ordered admissible Virasoro basis, with lower block $A$, mixed block $B$, and length-$p$ block $D$,

$$
H=(-1)^p(D-B^tA^{-1}B).
$$

For $q=2m+3$, admissibility means parts at least two and $\lambda_i-\lambda_{i+m}\ge2$ whenever both entries exist. These are the standard filtered quotient basis vectors. The reference map is linear pair creation only:

$$
E_n\longmapsto-\sum_{a=1}^m\sum_{i=1}^{n-1}
a_{a,-i}b_{a,-(n-i)}.
$$

There is no Virasoro derivation term. The positive norm of an exterior monomial is the product of all its mode indices. Its radical is exactly the prescribed cluster ideal, so $Q_m$ is a definite form on the genuine associated-graded quotient. The factor $\alpha$ makes the comparison an equality at length one.

The [all-parameter length-two comparison](pair.md) is proved analytically in this batch. No length-two computation was repeated here. The earlier three Lee–Yang degree-three/four matrix comparisons are preserved in their [original record](../cluster-resummation/exterior/comparison.md) and were not rerun.

## New degree-five result

At $q=5$, the first degree-five weight is $30$. The new computations use weights $30$, $32$, and $34$. Weight $34$ is the first one with a two-dimensional new degree-five quasiprimary space, so it tests a genuine multiplicity matrix rather than only scalar quasiprimary norms and their descendants.

| Weight | Shorter-length dimension | Degree-five dimension | Inertia of $H-(11/5)^5Q_1$ |
| --- | --- | --- | --- |
| 30 | 74 | 1 | $(1,0,0)$ |
| 32 | 93 | 2 | $(2,0,0)$ |
| 34 | 115 | 5 | $(5,0,0)$ |

All differences are strictly positive definite. Exact rational congruence pivots, matrices, and the ordered lower and upper bases are saved in [q5.jsonl](q5.jsonl), with a [passed certificate](q5-certificate.json). For scale, the relative eigenvalue of $H$ with respect to $(11/5)^5Q_1$ at weight thirty is approximately $1.0312238$; at weight thirty-two the two values are approximately $1.0308641$ and $1.0312238$. These decimals only illustrate the size of the exact positive differences.

The full shorter-length form is computed on the filtered quotient basis. Its nondegeneracy and expected alternating inertia are checked exactly before taking the Schur complement. No full universal weight-space matrix or floating-point eigenvalue decision is used.

## New two-color result

The [two-color calculation](q7/README.md) gives strict positivity of

$$
H_{7,p,h}-(17/7)^pQ_{2,p,h}
$$

at the four new blocks

$$
(p,h)=(3,8),(3,10),(4,12),(4,14),
$$

with dimensions $1,3,1,3$, respectively. The exact matrices and positive pivots are saved separately in that directory. These checks use the actual distance-two quotient basis and include the cross-color exterior terms.

## Interpretation

No counterexample occurred in the requested new blocks. The degree-five and two-color comparisons extend the evidence to new lengths, multiplicities, and color number. They do not establish the candidate inequality at other weights or lengths. In particular, positivity of the reference and equality of its radical with the cluster ideal do not automatically compare it with the nonlinear Virasoro Schur metric.

The [ground-symbol theorem](ground/README.md) separately proves the comparison on $T^p$ at weight $2p$ for $p=3,4,5$ and every integer $m\ge1$. It is strict for $m\ge p$; for $m<p$ the graded class and reference both vanish. The proof exhibits positive shifted polynomial factors on the entire parameter half-line, using only three small generic-central-charge matrices. It is not an extrapolation from the finite tests above.

The [first-coefficient calculation](asymptotic.md) identifies a positive pair-operator coefficient in the comparison at every degree. It proves eventual comparison for each fixed weight block as $q\to\infty$. It does not control the remainder uniformly in weight or at fixed minimal-model parameter.

A separately requested [actual-frontier check at weight forty-four](../weight-forty-four/README.md) also passes the stronger reference comparison in Lee–Yang degrees five and six, with dimensions $70$ and $2$. It reuses the actual Schur matrices computed for that one frontier weight; it is not an additional scan behind the small-block experiment above.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/reference-comparison/q5.py
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/reference-comparison/q7/comparison.py
```

The degree-five implementation supports an explicitly requested new weight through `--weight` and preserves prior records with `--append`; duplicate weights are rejected. The present batch stops after the displayed blocks. All completed comparison processes returned exit code zero.
