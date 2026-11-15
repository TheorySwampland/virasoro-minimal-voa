# Lee–Yang reference comparison

Status: the proposed operator inequality passes the three requested matrix blocks exactly. This is new finite evidence for a comparison with the exterior reference, not an all-weight or all-length proof.

Let `H_(p,h)` be the corrected **primal** Schur-complement metric at `c=-22/5`, and let `Q_(1,p,h)` be the positive one-color reference from [the exact exterior construction](README.md). The tested hypothesis is

\[
H_{p,h}\succeq\left(\frac{11}{5}\right)^pQ_{1,p,h}.
\]

Both forms use the same FNO gap basis, with mode indices at least two and adjacent indices differing by at least two. The actual form is computed as `H=(-1)^p(D-BᵀA⁻¹B)`, where `A` contains all shorter-length FNO vectors at the same weight. The reference uses only pair creation,

\[
E_n\longmapsto-\sum_{i=1}^{n-1}a_{-i}b_{-(n-i)}.
\]

No fermionic derivation term is included. Consequently lower-length corrections have zero image in its highest `2p`-fermion sector, and the reference is well-defined on the associated-graded quotient. The positive norm of an exterior basis monomial is the product of all its mode indices.

## Exact result

| Length `p` | Weight `h` | FNO block dimension | Difference inertia |
| --- | --- | ---: | --- |
| 3 | 14 | 2 | `(2,0,0)` |
| 3 | 18 | 7 | `(7,0,0)` |
| 4 | 24 | 5 | `(5,0,0)` |

The entries list positive, negative, and zero dimensions of `H-(11/5)^p Q`. Every rational congruence pivot is strictly positive. In particular, the weight-eighteen and weight-twenty-four tests include the relevant multiplicity spaces, so these are matrix comparisons rather than comparisons of a single selected norm.

The full exact matrices, ordered bases, and rational pivots are saved in [comparison.json](comparison.json). The implementation is [comparison.py](comparison.py). It stops after a negative direction if one occurs, or after the three specified blocks; no additional blocks were scanned.

Run from the repository root:

```sh
uv run --with python-flint --with sympy python research/virasoro-graded-unitarity/work/cluster-resummation/exterior/comparison.py
```

The calculation completed successfully. The observed positive differences do not establish that the inequality persists at other weights or lengths.
