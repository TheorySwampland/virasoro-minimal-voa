# Exact computation

This directory records an exact finite exploration, not an all-weight proof. The arithmetic uses Python 3.14.6 and `python-flint` 0.9.0. The result has not been independently reviewed.

## Result

The full vacuum Gram calculation finds the required filtration nondegeneracy and alternating orthogonal-layer sign for every odd $q$ from $5$ through $17$, every weight $0\leq h\leq22$, and every filtration step. This covers $161$ weight matrices and $1008$ restrictions. The code compares each principal-submatrix rank with the rank of its columns in the full Gram matrix, so a null direction introduced merely by restriction would be detected.

The generic-central-charge calculation and the argument below give a stronger result in a smaller filtration range: for **every odd $q\geq5$**, every $0\leq h\leq34$, and every $0\leq p\leq3$, the restriction to $G_p\cap V_{q,h}$ is nondegenerate and its orthogonal layer $W_{p,h}$ has sign $(-1)^p$. This is a computer-assisted finite-weight result. It says nothing about $p\geq4$ outside the full scan, or about $h\geq35$.

The two-point form in the problem has the same filtered inertia as the usual contravariant form $S$; see the separate geometric derivation in the research record. For a quasiprimary of weight $\Delta>0$ and its $k$th translation descendant, the respective multipliers are $(2\Delta)_{2k}$ and $k!(2\Delta)_k$, whose ratio is positive. The filtration is stable under $L_{-1},L_0,L_1$, so this comparison respects every filtration step.

## Command

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 python research/virasoro-graded-unitarity/work/computation/gram.py --q 5 7 9 11 13 15 17 --max-weight 22 --quiet --output research/virasoro-graded-unitarity/work/computation/scan.jsonl
uv run --with python-flint==0.9.0 python research/virasoro-graded-unitarity/work/computation/determinant.py --max-weight 34 --output research/virasoro-graded-unitarity/work/computation/determinant.jsonl
uv run --with python-flint==0.9.0 python research/virasoro-graded-unitarity/work/computation/certificate.py
```

The full scan and symbolic calculation each take several minutes on the configured Apple M2. The certificate postprocessing takes less than a second. The exact output files are retained; the certificate includes their SHA-256 hashes.

## Method

`gram.py` uses the universal vacuum PBW basis $L_{-\lambda_1}\cdots L_{-\lambda_r}\Omega$, with decreasing parts $\lambda_i\geq2$, and recursively applies the Virasoro commutator

$$
[L_m,L_n]=(m-n)L_{m+n}+\frac{c}{12}(m^3-m)\delta_{m+n,0}.
$$

It uses $S(\Omega,\Omega)=1$ and $L_n^*=L_{-n}$. Intermediate tuples are interpreted as ordered operator words and need not remain in PBW order; the recursion evaluates such words algebraically. The certificate's vector-equality check separately puts every word into PBW order by adjacent commutator swaps before testing cancellation. At a minimal charge the radical of the universal vacuum form is the kernel of the map to the simple VOA. Consequently the rank of the columns indexed by length at most $p$ is exactly the dimension of the filtered image in the simple VOA. Rational congruence elimination gives inertia without floating-point eigenvalue tolerances; if no diagonal pivot is available, a nonzero off-diagonal entry gives a diagonal pivot after replacing one basis vector by the sum of two basis vectors.

`determinant.py` instead sets $c$ to a polynomial variable and uses exact polynomial Bareiss elimination. Let $D_{p,h}(c)$ be the determinant on the universal length-at-most-$p$ space. Only its monic irreducible factors and their multiplicities are saved; nonzero constant prefactors are irrelevant to root location. The code then records the factors of

$$
E_{p,h}(c)=\frac{D_{p,h}(c)D_{p-1,h-1}(c)}{D_{p-1,h}(c)D_{p,h-1}(c)}.
$$

Here empty or absent spaces contribute determinant $1$. Up to a nonzero constant, $E_{p,h}$ is the determinant of the new length-$p$ quasiprimary block after orthogonal projection against the preceding length. Indeed, $L_1$ on the PBW space is independent of $c$, and the decomposition into quasiprimary translation towers is compatible with length. Descendant norm multipliers are positive constants independent of $c$. Passing from $h-1$ to $h$ cancels all older towers, and passing from $p-1$ to $p$ removes the preceding quasiprimary filtration step.

`certificate.py` checks the following facts in the generated table, using rational-polynomial arithmetic:

* Every pair $1\leq p\leq3$, $0\leq h\leq34$ is present.
* Each stored $E_{p,h}$ factor list agrees with the indicated quotient of stored $D$ factor lists.
* Except for $c+68/7$, every irreducible numerator or denominator factor has coefficients of one sign after substitution $c=-22/5-x$. Thus it has no zero at $x>0$.
* The exceptional factor $c+68/7$ occurs exactly once, in $E_{3,6}$.
* The factor $c+22/5$ occurs exactly once in $E_{2,4}$ and in every $E_{3,h}$ with $6\leq h\leq34$, $h\ne7$. Every other checked factor has nonzero constant coefficient after the substitution, hence is nonzero at $c=-22/5$ too.
* The explicit singular vectors displayed below are annihilated by every positive Virasoro mode up to their weights.
* Every full-scan record is present and passes both the rank and sign checks.

The certificate verifies root location and consistency of the **generated determinant-factor data**. It does not independently regenerate the Gram matrices or rederive their factorizations. Its mathematical conclusion depends on the supplied Virasoro-recursion and exact-determinant generator, as well as the reduction argument below.

## Finite theorem

For $c\to-\infty$, rescale each PBW vector of length $r$ by $(-c)^{-r/2}$. The Gram matrix tends to a diagonal matrix: the entry for a partition having multiplicity $m_n$ of part $n$ has sign $(-1)^r$ and magnitude

$$
\prod_{n\geq2}m_n!\left(\frac{n(n^2-1)}{12}\right)^{m_n}>0.
$$

Different partitions of the same length have lower-degree pairings; pairings of different lengths have degree at most the smaller length and hence vanish after the rescaling. This proves the initial alternating inertia for every fixed weight and length. It also gives alternating definiteness of the quasiprimary layers, because the global-conformal decomposition is compatible with the filtration and has positive descendant multipliers.

The factor certificate implies that none of the relevant determinants vanishes for $c<-68/7$. Inertia is constant there, so every new length-$p$ block, $p\leq3$, has sign $(-1)^p$ throughout that interval. This handles every odd $q\geq9$.

At $q=7$, $c=-68/7$, the only new quasiprimary zero occurs in length three at weight six. Its radical vector is

$$
v_6=L_{-2}^3\Omega-\frac{11}{7}L_{-4}L_{-2}\Omega
-\frac17L_{-3}^2\Omega-\frac{38}{49}L_{-6}\Omega.
$$

The zero is simple, so the kernel has dimension one. The negative-definite block for $c<-68/7$ has a negative-semidefinite limit; removing this genuine radical leaves a negative-definite block. Every other quasiprimary block remains nondegenerate. Translation descendants preserve these conclusions at all the recorded weights.

For $-68/7<c<-22/5$, the only sign change is the one-dimensional length-three quasiprimary at weight six: it becomes positive after crossing its simple zero. All other new length-three quasiprimary blocks remain negative definite, and the length-two blocks remain positive definite.

At $q=5$, $c=-22/5$, the weight-four singular vector is

$$
v_4=L_{-2}^2\Omega-\frac35L_{-4}\Omega.
$$

Its positive one-dimensional length-two quasiprimary block vanishes and is removed in the simple quotient. For every $h\geq6$, $h\ne7$, the quasiprimary projection of $L_{-(h-4)}v_4$ gives a nonzero radical vector of length at most three. To see nonvanishing, pass to the associated length-graded differential polynomial algebra and then quotient by total derivatives. The leading class is represented, up to a nonzero scalar, by

$$
x_1^{h-6}+x_2^{h-6}+x_3^{h-6}
\quad\text{in}\quad
\mathbb C[x_1,x_2,x_3]^{S_3}/(x_1+x_2+x_3).
$$

For $h=6$ it is the nonzero constant $3$. For $h\geq8$, evaluation at $(1,1,-2)$ gives $2+(-2)^{h-6}\ne0$. The excluded weight $h=7$ has no new length-three quasiprimary. Quasiprimary projection preserves the class modulo translation, so these radical vectors are nonzero before passing to the simple quotient. The projection remains in the singular ideal because that ideal is stable under $L_{-1}$ and $L_1$.

At each of these weights the determinant has a simple $c+22/5$ zero. Thus the radical just exhibited is the entire kernel. At weight six the sole anomalous positive length-three direction disappears; at all higher relevant weights the negative blocks become negative semidefinite and then negative definite after quotienting by their genuine radical. Lower-length quasiprimary blocks at these weights are nondegenerate, so their Schur complements are well-defined at the boundary. The weight-four null direction and its translation tower are handled separately as above.

Combining the quasiprimary blocks with their positive translation multipliers proves the stated finite theorem for all odd $q\geq5$, $h\leq34$, and $p\leq3$.

## Limitation

The factor pattern is suggestive of an all-weight root-location theorem, but the present certificate only checks weights through $34$. For example, the weight-eight length-three block has a genuine nonminimal quadratic factor

$$
c^2+\frac{661}{210}c-\frac{251}{1050},
$$

so a claim that all filtered determinant roots are minimal-model charges would be false. The useful observed property is that the extra roots stay to the right of $c=-22/5$, not that they are absent. Extending this root control to every weight and every filtration length remains an unresolved route toward the full proposition.
