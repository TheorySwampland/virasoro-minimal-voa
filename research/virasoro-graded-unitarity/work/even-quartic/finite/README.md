# The two missing even weights for $q=9$

**Status: exact proof-prefix certificate passed, not independently reviewed.** This record treats only quasiprimary weights $24$ and $26$ at $c_9=-46/3$. These are the two even weights between the existing finite prefix and the new analytic even-weight argument. It does not extend a positivity cutoff in place of that argument.

## Result

The universal quasiprimary space of length at most four has the following exact Gram inertias. An inertia lists positive, negative, and zero dimensions.

| Weight | Length-two dimension | Length-three dimension | New length-four dimension | Lower inertia | Full inertia | Quartic Schur inertia |
| --- | --- | --- | --- | --- | --- | --- |
| 24 | 1 | 4 | 10 | $(1,4,0)$ | $(11,4,0)$ | $(10,0,0)$ |
| 26 | 1 | 4 | 12 | $(1,4,0)$ | $(13,4,0)$ | $(12,0,0)$ |

Thus the new quartic orthogonal layer is positive definite at both weights, and both full quasiprimary restrictions are nondegenerate. The [saved certificate](certificate.json) reports `passed` and records the data hashes.

## Exact construction

The script [q9.py](q9.py) imports the existing length-at-most-four quasiprimary construction from [anchor.py](../../quartic/anchor.py) and the exact Virasoro commutator engine. It does not change either source.

At each requested weight, it constructs $\ker L_1$ in the universal PBW space with parts at least two and length at most four. The $L_1$ action is independent of $c$, and intermediate operator words are put into PBW order before the kernel is calculated. The basis is ordered compatibly with length. Only 113 and 141 filtered PBW vectors are used at weights 24 and 26, respectively; the full weight spaces are not constructed.

At $c=-46/3$, write the exact quasiprimary Gram matrix as

$$
\begin{pmatrix}A&B\\ B^t&D\end{pmatrix},
$$

where $A$ is the block of lengths at most three. It is invertible, with the lower inertia shown above. The quartic block after orthogonal projection is

$$
Q_4=D-B^tA^{-1}B.
$$

Every pivot in a rational $LDL^t$ elimination of $Q_4$ is strictly positive. This proves positive definiteness exactly, without floating-point eigenvalues or determinant-sign inference. The complete quasiprimary basis, Gram matrix, Schur matrix, and positive pivots are retained in [q9.jsonl](q9.jsonl).

The code also records the existing $q=9$ prefix through weight 22 from [scan.jsonl](../../computation/scan.jsonl), whose [original certificate](../../computation/certificate.json) already verifies all filtration steps there. That prefix is read as existing evidence; it is neither recomputed nor modified.

## Simple quotient

No additional classical-freeness assumption is needed for the two new quasiprimary blocks. Any vector in the full Shapovalov radical is orthogonal to the restricted quasiprimary space. Since the computed restriction is nondegenerate, its intersection with that radical is zero. The map to the simple VOA is therefore injective on these quasiprimary spaces and preserves their forms.

This does not assert that the entire universal weight-24 or weight-26 filtered space has no radical. In particular, translation descendants of the already known weight-eight singular vector are handled by the previous quasiprimary blocks and the simple quotient. The compatible global-$\mathfrak{sl}_2$ decomposition separates those older towers from the new quasiprimary spaces computed here.

The proven lower-degree theorem supplies the signs through length three at every weight. Together with the [analytic even-weight argument](../schur.md), its [pair bound](../pair/README.md), the separate [odd-weight argument](../../odd-quartic-gap/README.md), and the existing prefix through weight 22, these two calculations fill the remaining even-weight gap in the $q=9$ degree-four proof. Positive descendant multipliers and the established filtered equivalence of the two-point form and ordinary contravariant form transfer the quasiprimary conclusion to the prescribed form.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/even-quartic/finite/q9.py
```

The command computes exactly the two displayed weights, writes the matrix data and certificate, and terminates. The recorded execution returned exit code zero. No process remains running.
