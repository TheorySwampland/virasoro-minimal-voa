# Low-weight determinant barrier

This directory supplies the finite low-weight part of the large-$q$ quartic argument. It is a computer-assisted lemma over an entire central-charge interval, rather than a scan of selected minimal-model charges. The result remains subject to independent review.

## Lemma

For every real $c\leq-232/11$, every $0\leq h\leq19$, and every $0\leq p\leq4$, the ordinary contravariant form on the universal vacuum length-at-most-$p$ space is nondegenerate, and its new length-$p$ orthogonal layer has sign $(-1)^p$.

Consequently, the same conclusion holds in every simple $V_q$ with odd $q\geq11$, at these weights and filtration degrees. The separate analytic argument for $h\geq20$ is needed to obtain an all-weight statement; this finite lemma does not replace that argument.

## Exact certificate

The unchanged [generic determinant generator](../../../computation/determinant.py) computes the principal Gram determinant $D_{p,h}(c)$ in universal decreasing PBW words with parts at least two and length at most $p$. It uses the exact Virasoro commutator recursion and rational-polynomial Bareiss elimination, then records the monic irreducible factors. Nonzero constant prefactors do not affect root location.

The saved table [determinant.jsonl](determinant.jsonl) contains every one of the 80 pairs $1\leq p\leq4$, $0\leq h\leq19$. For every factor $f(c)$, [certificate.py](certificate.py) substitutes

$$
c=-\frac{232}{11}-x
$$

and checks exactly that all nonzero coefficients of $f(-232/11-x)$ have the same sign and that the constant coefficient is nonzero. Therefore no factor, and hence no restricted determinant, vanishes for $x\geq0$.

At $c\to-\infty$, rescale a PBW vector of length $r$ by $(-c)^{-r/2}$. The Gram matrix tends to the diagonal oscillator form with sign $(-1)^r$: its absolute diagonal entry for multiplicities $m_n$ is

$$
\prod_{n\geq2}m_n!\left(\frac{n(n^2-1)}{12}\right)^{m_n}>0.
$$

Different partitions pair only in lower degree. Inertia is constant on a connected interval without determinant zeros. Applying this to each filtration restriction proves nondegeneracy and the alternating sign of each successive orthogonal layer throughout $c\leq-232/11$.

At a minimal-model charge, a vector in the full contravariant radical is orthogonal to every restricted space. Restricted nondegeneracy therefore implies that the map from the universal filtered space to the simple VOA is injective at these weights and lengths. The lemma passes to the simple quotient without additional null directions. The previously proved filtered equivalence of the two-point form and the ordinary contravariant form transfers the conclusion to the form in the research problem.

The certificate verifies root location in the generated factor data. It depends on the supplied exact Gram and determinant generator and does not independently regenerate those matrices.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 python research/virasoro-graded-unitarity/work/computation/determinant.py --max-length 4 --max-weight 19 --output research/virasoro-graded-unitarity/work/quartic/large-q/finite/determinant.jsonl
uv run --with python-flint==0.9.0 python research/virasoro-graded-unitarity/work/quartic/large-q/finite/certificate.py
```

The original computation files and earlier result tables are unchanged. The new [certificate](certificate.json) records coverage, the number of checked factors, and the SHA-256 hash of the generated table.
