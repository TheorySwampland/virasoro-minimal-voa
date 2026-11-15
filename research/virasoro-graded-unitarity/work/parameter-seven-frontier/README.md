# Parameter-seven weight-twenty-four frontier

**Status: exact finite result passed, not independently reviewed.** At $q=7$, the full prescribed filtration has the required nondegeneracy and graded positivity at weight $24$. Combined with the prior signature deduction below, this covers every weight through $24$. A separate [translation argument](translation.md) then proves weight $25$ without a further Gram calculation. No higher-weight sign is inferred from these finite matrices.

## Prior boundary

The [parameter-seven quartic theorem](../q7-even-sector/theorem.md) proves the signs and nondegeneracy through $G_4$ at every weight. The true FNO basis has parts at least two and distance-two gaps at least two. Its smallest length-six partition is

$$
(6,6,4,4,2,2),\qquad 6+6+4+4+2+2=24.
$$

Therefore every weight below $24$ satisfies $V_{7,h}=G_5V_{7,h}$. Only length five can remain beyond the proved lower layers. The already completed [Kent/FNO total-signature comparison](../algebraic/signature-note.md) includes $q=7$ through weight $200$. Using only its range below $24$, signature additivity forces the orthogonal complement of $G_4$ to have signature minus its dimension. The complement is nondegenerate because $G_4$ and the full simple-module form are nondegenerate. It is consequently negative definite.

This is the one-unknown-layer step explained in the [signature-bootstrap argument](../signature-bootstrap/README.md). It proves the previous full boundary through weight $23$ without a new Gram or signature calculation. At weight $24$, both lengths five and six occur, so total signature alone no longer determines their separate signs.

## True quotient basis

The new calculation uses every admissible FNO monomial at weight $24$, ordered first by length and then lexicographically. It works directly in the simple quotient basis; it does not discard arbitrary null directions of a universal restricted matrix. The length-graded quotient identification is the one recorded with the [exact cluster algebra](../cluster-resummation/exterior/README.md).

| Length | Dimension | Contravariant layer sign |
| --- | --- | --- |
| 1 | 1 | Negative, previously proved |
| 2 | 11 | Positive, previously proved |
| 3 | 36 | Negative, previously proved |
| 4 | 48 | Positive, previously proved |
| 5 | 20 | Negative, proved here |
| 6 | 1 | Positive, proved here |

The full quotient dimension is $117$, and the complete lower space $G_4$ has dimension $96$. No length greater than six occurs at this weight.

## Successive Schur form

The script [check.py](check.py) constructs one exact quotient Gram matrix $S$ at $c=-68/7$ using the Virasoro commutator. Partition the basis into lengths at most four and the remaining lengths five and six:

$$
S=\begin{pmatrix}A&C\\C^t&D\end{pmatrix},
\qquad
D-C^tA^{-1}C=\begin{pmatrix}S_5&M\\M^t&S_6\end{pmatrix}.
$$

The inverse of the complete $96$-dimensional lower block exists exactly. Its previously proved sign is used as an input; the earlier quartic quasiprimary calculation is not repeated. The new corrected contravariant blocks are

$$
H_5=-S_5,
\qquad
H_6=S_6-M^tS_5^{-1}M.
$$

Rational $LDL^t$ elimination gives twenty strictly positive pivots for $H_5$, so its inertia is $(20,0,0)$. The length-six block is the positive scalar

$$
\boxed{\quad
H_6=\frac{18228423257807759472084440832}{746345171118803639987}>0.
\quad}
$$

Thus both new restricted layers are nondegenerate and have the required signs. In particular, $G_5$ is nondegenerate, and the final length-six complement is positive. The resulting full contravariant inertia is $(60,57,0)$ by addition of the established layer inertias.

The notation $H_5,H_6$ here denotes corrected **contravariant** Schur matrices. The [filtered form equivalence](../form/form-reduction.md) transfers their sign and nondegeneracy conclusions to the prescribed two-point form $B_h$ and the positive corrected form in the research question. It does not identify the displayed scalar with an untransformed two-point norm.

## Certificate

[matrix.json](matrix.json) retains the full ordered basis, the full exact quotient Gram matrix, the Schur block after removing $G_4$, both corrected matrices, the mixed block, and every positive rational pivot. [certificate.json](certificate.json) reports `passed` and records the matrix-data hash.

All arithmetic is exact FLINT rational arithmetic. Positive definiteness is certified by the positive pivots, not by floating-point eigenvalues or the determinant sign alone. The script would preserve a rational negative or kernel witness, including its coordinates in the full FNO basis, if either layer failed; no such direction occurred.

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 python research/virasoro-graded-unitarity/work/parameter-seven-frontier/check.py
```

Only weight $24$ is computed. The recorded execution returned exit code zero and both new certificates passed. No process remains running, and no earlier proof or data file was modified.
