# Positive-Witt cohomology

Status: an external Noetherianity theorem proves eventual vanishing of the first cohomology at each fixed length. It supplies no explicit last nonzero weight. The sharper cutoff proposed below remains unproved beyond the one-particle case; one new two-particle block has been computed exactly. No graded-positivity conclusion is inferred from these cohomology facts alone.

## Coefficient module

Let \(E_r\) be the full Yang–Lee associated-graded length-\(r\) space. Its restricted dual is

\[
M_r=E_r^\vee=\Delta(z_1,\ldots,z_r)^2\operatorname{Sym}_r.
\]

The natural polynomial-vector-field action is

\[
D_n=\sum_{i=1}^r\left(z_i^{n+1}\partial_{z_i}+2(n+1)z_i^n\right),
\qquad n\ge1.
\]

Thus \(M_r\) is a submodule of the tensor product of \(r\) polynomial density modules of weight two. Symmetry is preserved. Divisibility by \(\Delta^2\) is also preserved, because differentiating the Vandermonde introduces only the polynomial divided differences

\[
\frac{z_i^{n+1}-z_j^{n+1}}{z_i-z_j}.
\]

In fact this argument works for all polynomial vector fields, but only the positive subalgebra is needed here.

The lowest conformal weight of \(M_r\) is \(r(r+1)\): its polynomial degree starts at \(r(r-1)\), and the density grading adds \(2r\).

## Eventual vanishing

Feigin, Kanel-Belov, and Khoroshkin prove that, for a finite-codimension subalgebra of polynomial vector fields and a submodule of a finite tensor product of tensor-field modules, Lie algebra homology is finite-dimensional in every homological degree. Apply their Theorem 5.1 to \(\mathsf L_1=\operatorname{span}\{z^{n+1}\partial_z:n\ge1\}\) and \(M_r\). The version used is [arXiv:2211.08510v4, 7 November 2026](https://arxiv.org/html/2211.08510v4#S5.SS1), whose revised Noetherianity proof replaces the earlier version identified by the authors as having a gap.

It follows that

\[
\dim H_1(\mathsf L_1;M_r)<\infty.
\tag{1}
\]

This has an immediate graded consequence. Give \(e_n=z^{n+1}\partial_z\) degree \(n\); a homogeneous Chevalley–Eilenberg chain has total conformal weight equal to the module weight plus the sum of its mode indices. Every component is finite-dimensional, and the differential preserves total weight. Therefore (1) implies that there is a finite integer \(b_r\) such that

\[
H_1(\mathsf L_1;M_r)_h=0\qquad(h>b_r).
\tag{2}
\]

No value of \(b_r\) is extracted from the theorem in this note.

## Duality and sign

The natural vector-field basis satisfies

\[
[e_n,e_m]=(m-n)e_{n+m},
\]

whereas the positive Virasoro basis satisfies \([L_n,L_m]=(n-m)L_{n+m}\). The isomorphism is \(e_n\mapsto-L_n\).

On \(E_r\), the known length-preserving action is \(A_n\); its ordinary transpose is \(D_n\). Under the displayed Lie-algebra isomorphism, the action on \(E_r\) is \(-A_n\), exactly the contragredient action to \(D_n\). Standard finite-component graded duality therefore gives

\[
H^1(\mathfrak n_+;E_r)_h
\cong H_1(\mathsf L_1;M_r)_h^*.
\tag{3}
\]

Consequently

\[
\boxed{\qquad H^1(\mathfrak n_+;E_r)_h=0
\quad\text{for every sufficiently large }h,
\text{ at each fixed }r.\qquad}
\tag{4}
\]

Here cochains have fixed total weight: a one-cochain sends \(L_n\) into \(E_{r,h-n}\). Only finitely many \(n\) occur at a fixed \(h\). Thus (3) concerns the graded cohomology relevant to the selector equations, and does not assert a finite-dimensionality result for arbitrary ungraded cochains on a completed Lie algebra.

## Proposed sharp cutoff

The stronger target is

\[
H^1(\mathfrak n_+;E_r)_h=0
\qquad\bigl(h>(r+1)(r+2)\bigr).
\tag{5}
\]

For \(r=1\), the [one-particle calculation](../one-particle.md) proves that the nonzero first-cohomology weights are exactly four, five, and six. Thus (5) holds in that case. This fact is substantially stronger than the existence of an unspecified cutoff in (4).

The cyclic presentation of \(M_r\) suggests studying its relation generators in relative degrees \(r+1,\ldots,2r+2\). The initial terms of the character quotient \(\prod_{n\ge r+1}(1-q^n)\) are consistent with that range. They do not prove that higher relation generators are absent, because homological cancellations can occur. Neither half-Witt cyclicity nor the character alone establishes (5).

## One exact two-particle block

A targeted calculation tests \(r=2\), \(h=13\), immediately above the proposed cutoff twelve. In divided-Vandermonde coordinates \(s=z_1+z_2\), \(p=z_1z_2\), the raising action is

\[
D_n=p_{n+1}\partial_s+p\,p_n\partial_p
+(n+5)p_n+\sum_{k=1}^{n-1}p_kp_{n-k},
\]

where \(p_0=2\), \(p_1=s\), and \(p_k=sp_{k-1}-pp_{k-2}\). The primal lowering matrices are its transposes.

The exact Chevalley–Eilenberg block has

\[
\dim C^0=4,\qquad\dim C^1=16,\qquad\dim C^2=14,
\]

\[
\operatorname{rank}d_0=4,\qquad\operatorname{rank}d_1=12,
\qquad d_1d_0=0.
\]

Hence \(H^1(\mathfrak n_+;E_2)_{13}=0\). The integer matrices and exact rational pivots are recorded in [r2-weight13.json](r2-weight13.json), with the calculation in [r2-weight13.py](r2-weight13.py). This is one newly chosen block, not a cutoff scan or an all-weight inference.

```sh
uv run --with sympy python research/virasoro-graded-unitarity/work/half-witt-selector/cohomology/r2-weight13.py
```

## Selector boundary

The cohomology result is independent of a choice of layer metric. The [cohomological injection](../README.md) sends the metric-orthogonal complement of the \(Z\)-images into \(H^1(\mathfrak n_+;E_{p-1})_h\), under the stated lower-weight positivity and current nondegeneracy hypotheses. Its energy/creation argument shows that a coboundary has zero preimage.

Combining that injection with (4) proves eventual \(Z\)-spanning at every fixed length, subject to those induction hypotheses. The homology theorem itself is unconditional. The cutoff is not effective here, and compatibility of the positive Riccati solution with the linear half-Witt equations remains a distinct condition.
