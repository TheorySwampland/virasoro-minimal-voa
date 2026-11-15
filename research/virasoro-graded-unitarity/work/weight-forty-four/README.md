# Weight forty-four frontier

Status: the actual Lee–Yang filtration forms at weight $44$ pass exactly in the two previously uncontrolled degrees, $5$ and $6$. This is a single targeted check at the boundary of the [signature bootstrap](../signature-bootstrap/README.md), not a larger weight scan. The result remains subject to independent review.

## True quotient calculation

At $q=5$, $c=-22/5$, use the FNO basis with parts at least two and adjacent gaps at least two. The length dimensions at weight $44$ are

$$
(d_1,d_2,d_3,d_4,d_5,d_6)=(1,20,102,169,70,2).
$$

There are no longer basis words: length seven has minimum weight $7\cdot8=56$. The full weight space therefore has dimension $364$. The degree-at-most-four block has dimension $292$ and is nondegenerate by the established all-weight quartic theorem.

The code computes the ordinary contravariant Gram matrix on this genuine simple-quotient basis using exact Virasoro commutators. It first removes all lengths at most four simultaneously, leaving a two-by-two block decomposition by lengths five and six:

$$
\begin{pmatrix}S_5&B_{56}\\B_{56}^t&D_6\end{pmatrix}.
$$

The corrected forms are then

$$
H_5=-S_5,
\qquad
H_6=D_6-B_{56}^tS_5^{-1}B_{56}.
$$

Thus the degree-six calculation includes the entire degree-five block, rather than merely projecting against lengths at most four. Both inverses are exact rational matrix inverses.

## Result

All congruence pivots are strictly positive in both corrected matrices:

| Degree | Dimension | Corrected inertia |
| --- | --- | --- |
| 5 | 70 | $(70,0,0)$ |
| 6 | 2 | $(2,0,0)$ |

The entries list positive, negative, and zero dimensions. Together with the existing lower-degree theorem, this proves all filtration nondegeneracy and required layer signs at weight $44$. The filtered equivalence of the ordinary form and the prescribed two-point form transfers the statement to the research problem's normalization.

[matrix.json](matrix.json) contains the full ordered basis by length, the two exact corrected matrices, and every positive rational pivot. [certificate.json](certificate.json) reports `passed` and records its hash. No floating-point eigenvalue decision or determinant-sign substitute is used.

The $364\times364$ Gram matrix took about $0.18$ seconds to construct. The complete exact calculation, including the $292\times292$ lower-block inverse and both positivity certificates, completed in about $7.1$ seconds. The execution handle returned exit code zero.

## Scope

No counterexample to graded positivity occurs at this frontier. This conclusion concerns weight $44$ only. Weight $45$ is not automatic: the length-six translation-free excess ring has a degree-three generator, so it contains a new quasiprimary there. No calculation at weight $45$ or above was launched.

The optional [reference comparison](reference.json) also passes strictly: $H_5-(11/5)^5Q_{1,5}$ is positive definite in dimension $70$, and $H_6-(11/5)^6Q_{1,6}$ is positive definite in dimension $2$. It uses only the already computed actual matrices and the linear pure-creation exterior map. The comparison completed in about $2.4$ seconds and does not replace the actual-form certificate above or require another Virasoro Gram computation.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 python research/virasoro-graded-unitarity/work/weight-forty-four/check.py
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/weight-forty-four/reference.py
```

The script fixes the weight to $44$ and the new degrees to five and six. Earlier data and certificates are unchanged.
