# Sector bound

Status: exact all-weight bound for the negative six-fermion contribution of a hard-core quartic Bochner vector. The later [quadratic-correction proof](../volterra-bound/correction/README.md), using certified raw scalar bounds, controls the combined two- and four-fermion contribution and completes the [Lee–Yang quartic theorem](../quartic/lee-yang-theorem.md). The direct corrected two-fermion estimate discussed below was an intermediate target; it is not required by the completed combined-sector proof.

## Quadratic normal map

Use the [determinant realization](kernel.md), and give the symmetric-matrix pair space \(\mathcal W\) the metric \(\frac12\operatorname{Tr}(ZZ^*)\). The linear map \(Z_1:D_2\to\mathcal W\) is isometric. The quadratic map \(Z_2:\operatorname{Sym}^2D_2\to\mathcal W\) takes values perpendicular to \(Z_1D_2\), by the Bochner condition.

Let \(Q_2=\frac12\operatorname{Tr}(Z_2Z_2^*)\), viewed as a form relative to \(g_2\). Its eigenvalue on the two-particle quasiprimary of even weight \(\ell\ge4\) is

\[
\eta_\ell=\frac{144}{(\ell-3)(\ell-2)(\ell+1)(\ell+2)}.
\]

To derive this, use one ordinary free current \(J\), with \(T=\frac12:J^2:\). The two-current component of the weight-\(\ell\) quasiprimary projection of \(L_{-(\ell-2)}L_{-2}\Omega\) is the quasiprimary projection of \(J_{-(\ell-1)}J_{-1}\Omega\). Its norm is the generalized-free coefficient

\[
a_\ell^{(1)}=\frac{2(2)_{\ell-2}^2}{(\ell-2)!(\ell+1)_{\ell-2}}.
\]

The oscillator norm of the stress-tensor quasiprimary is \(a_\ell^{(2)}/4\), with \(a_\ell^{(2)}\) given in the [length-two note](../form/length-two.md). Therefore

\[
\eta_\ell=\frac{4a_\ell^{(1)}}{a_\ell^{(2)}},
\]

which simplifies to the displayed expression. In the actual two-fermion metric, which is \(\operatorname{Tr}\) rather than \(\frac12\operatorname{Tr}\), the corresponding squared map norm is \(2\eta_\ell\).

The sequence decreases, and on the complement of the lowest pair channel,

\[
0<\eta_\ell\le\eta_6=\frac3{14},\qquad \ell\ge6.
\]

## Cubic exterior map

The Gaussian map from \(\operatorname{Sym}^3\mathcal W\) to the balanced six-fermion sector has squared operator norm \(24\), when \(\mathcal W\) has metric \(\frac12\operatorname{Tr}\).

One convenient normalization check uses the Hilbert–Schmidt metric \(\operatorname{Tr}\) instead. In an orthonormal symmetric-matrix coordinate system, with diagonal coordinates \(x_i\) and off-diagonal coordinates \(u_{ij}=\sqrt2Z_{ij}\), the principal determinant is

\[
x_1x_2x_3+\frac1{\sqrt2}u_{12}u_{13}u_{23}
-\frac12\bigl(x_1u_{23}^2+x_2u_{13}^2+x_3u_{12}^2\bigr).
\]

Its bosonic Fock norm squared is

\[
1+\frac12+3\cdot\frac14\cdot2=3.
\]

The exterior image is the irreducible Schur module of Young shape \((2,2,2)\), occurring once in \(\operatorname{Sym}^3(\operatorname{Sym}^2H)\). The map is unitary-group equivariant, so its nonzero singular value is fixed by this highest-weight computation. Rescaling the one-pair metric by \(1/2\) multiplies its squared cubic operator norm by \(2^3\), giving \(24\). This also makes explicit why arbitrary exterior multiplication must not be treated as a contraction.

## Quartic insertion

Let \(\mathcal C_4\subset\operatorname{Sym}^4D_2\) be the hard-core subspace, equivalently the simultaneous kernel of all lowest-pair projections. In polynomial coordinates it is the subspace divisible by the squared Vandermonde.

The six-fermion component of a quartic Bochner vector comes from two copies of \(Z_1\) and one copy of \(Z_2\). Before applying the cubic exterior map, this is a three-particle bosonic Fock vector with two particles in \(Z_1D_2\) and one in its orthogonal complement. Its kernel is

\[
\frac12A^2Q_2.
\]

Because every selected pair of a hard-core vector has no lowest-pair component, the bound \(Q_2\le\eta_6g_2\) applies after the pair coproduct. Consequently the precursor map has squared norm at most

\[
\binom42\eta_6=6\cdot\frac3{14}=\frac97
\]

relative to \(g_4\). Equivalently, \(\frac12A^2Q_2\le6\eta_6(A^4/24)\) on this subspace. There is no further factor of three from placing the normal particle: its sector is orthogonal to the tangent sector and the bosonic Fock normalization already accounts for these placements.

Composing with the exterior map yields the all-weight bound

\[
\|v_{[6]}\|_{\mathrm{positive}}^2
\le24\cdot\frac97\,g_4(v,v)
=\frac{216}{7}\,g_4(v,v).
\]

Thus the negative six-fermion contribution is bounded below by \(-216/7\) times the oscillator form. Quadratic Schur subtraction changes only the two- and four-fermion components, so this bound also applies after that subtraction.

## Original remaining estimate

The quartic comparison argument allows a lower bound considerably weaker than positivity at \(c=-2\). The estimate above uses approximately \(30.86\) of the available negative allowance. What remains is a bound on the rank-one two-fermion map, including its change under projection away from the positive quadratic quasiprimary.

The bounded calculations in [sector.json](sector.json) showed that this contribution is small at weights 20 and 24, but did not supply an all-weight estimate. The later combined-sector argument linked above closes the quartic theorem without proving this stronger isolated-sector bound. The original exact matrices are reproduced by

```sh
uv run python research/virasoro-graded-unitarity/work/fermion-anchor/sector.py
```
