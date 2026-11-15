# Half-Witt selector

Status: the creation-defect spanning problem admits an exact cohomological reduction. A primary finite-homology theorem proves eventual spanning at each fixed length under the positivity induction hypotheses, without an explicit cutoff. The sharp cutoff and compatibility of the positive Riccati solution remain separate questions. No all-degree positivity theorem is asserted.

## Creation-defect space

Assume all corrected layer metrics at weights below \(h\) are positive. The Yang–Lee energy lemma then makes the current filtration restrictions nondegenerate, so the actual current metric \(H=H_{p,h}\) exists and is invertible, although its sign is not yet known.

Use the operators and linear equations of [the positive-half constraint](../reference-energy/half-witt.md):

\[
Z_{nm}=-E_mA_{-n}+E_nA_{-m}+(n-m)E_{n+m},
\qquad Z_{nm}^*H=B_{nm}.
\]

Let \(\mathcal Z_{p,h}\) be the span of their images, including the global \(n=1\) images. The latter already span every translation descendant. The problem is to control the remaining quasiprimary cokernel.

## Cohomological injection

Let \(w\) be \(H\)-orthogonal to \(\mathcal Z_{p,h}\). The exact linear equation implies

\[
C_nA_mw=C_mA_nw\qquad(n,m>0).
\tag{1}
\]

Set \(v_n=C_nw\in E_{p-1,h-n}\). The actual positive-half Virasoro relation and (1) give

\[
A_nv_m-A_mv_n=(n-m)v_{n+m}.
\tag{2}
\]

Thus \(n\mapsto v_n\) is a homogeneous degree-\(h\) one-cocycle of the positive Witt algebra \(\mathfrak n_+\), acting on the fixed symbol module \(E_{p-1}\) through the known \(A_n\).

If this cocycle is a coboundary, there is \(u\in E_{p-1,h}\) such that \(v_n=A_nu\). The classical Yang–Lee relation gives

\[
\sum_{n>0}E_nA_nu=0.
\]

On the other hand, corrected contravariance gives

\[
\sum_{n>0}E_nC_nw=-RHw,
\qquad
R=\sum_{n\ge2}E_nH_{p-1,h-n}^{-1}E_n^*>0.
\]

The strict positivity of \(R\) follows from the surjectivity of the collective creation map and the lower-weight positivity assumption. Consequently a coboundary forces \(RHw=0\), hence \(w=0\).

We have proved the injection

\[
\boxed{\quad
\mathcal Z_{p,h}^{\perp_H}
\hookrightarrow H^1(\mathfrak n_+,E_{p-1})_h,
\qquad
w\longmapsto[n\mapsto C_nw].
\quad}
\tag{3}
\]

In particular,

\[
\operatorname{codim}\mathcal Z_{p,h}
\le\dim H^1(\mathfrak n_+,E_{p-1})_h.
\tag{4}
\]

This argument uses the full actual positive-half relation, the classical creation identity, and lower-weight positivity. It does not assume that the current metric has the desired sign. It also does not identify cyclicity of the \(A_n\) module with creation-defect spanning.

## Eventual vanishing

Let \(r=p-1\), and consider the polynomial vector-field Lie algebra

\[
\mathfrak g=z^2\mathbb C[z]\partial_z.
\]

Its basis \(X_n=z^{n+1}\partial_z\), \(n\ge1\), obeys \([X_n,X_m]=(m-n)X_{n+m}\). The restricted dual

\[
M_r=E_r^*=\Delta(z)^2\operatorname{Sym}_r
\]

is a graded \(\mathfrak g\)-submodule of the tensor product of \(r\) polynomial tensor-density modules of weight two. Each tensor factor has action \(X_n=z^{n+1}\partial_z+2(n+1)z^n\); the diagonal action preserves \(\Delta^2\operatorname{Sym}_r\).

Feigin, Kanel-Belov and Khoroshkin prove that \(H_j(\mathfrak g;M)\) is finite dimensional for any submodule of a finite tensor product of polynomial tensor-field modules and any finite-codimension polynomial-vector-field subalgebra. We use [arXiv:2211.08510v4, Theorem 5.1](https://arxiv.org/abs/2211.08510v4); the version is specified because it repairs a gap in an earlier proof.

The grading and duality apply as follows. The \(X_n\) action on \(M_r\) is the transpose of \(A_n\). The isomorphism \(L_n\mapsto-X_n\) identifies the positive Witt bracket with \(\mathfrak g\), and pulls the contragredient action on \(M_r^*\) back to the required \(A_n\). At any fixed total weight, the Chevalley chain space \(\Lambda^j\mathfrak g\otimes M_r\) is finite dimensional. Its restricted graded dual is the corresponding fixed-weight cochain space. Therefore

\[
H^1(\mathfrak n_+,E_r)_h
\cong H_1(\mathfrak g,M_r)_h^*.
\tag{5}
\]

The homology theorem makes the right side nonzero at only finitely many weights. Combining (3) and (5) proves:

> For each fixed length \(p\), there is a finite bound \(h_*(p)\) such that the \(Z\)-images span \(E_{p,h}\) for every \(h>h_*(p)\) at which the lower-weight positivity induction hypotheses hold.

The theorem supplies neither an effective \(h_*(p)\) nor the proposed sharper cutoff \(p(p+1)\). The additional details and primary-source provenance are recorded in [the cohomology note](cohomology/README.md).

## Sharp boundary question

At the first weight \(h=p(p+1)\), the creation-defect images vanish while the layer is one-dimensional. Injection (3) therefore detects a nonzero cohomology class there. A useful sharp target is

\[
H^1(\mathfrak n_+,E_{p-1})_h=0
\quad\text{for every }h>p(p+1).
\tag{6}
\]

For \(p=2\), the [explicit one-particle calculation](one-particle.md) proves that the only cohomology weights are 4, 5, and 6. Hence the \(Z\)-images span every length-two layer at weights \(h\ge7\), under the stated induction hypotheses. The classes at weights 4 and 5 do not correspond to nonzero length-two Yang–Lee layers; weight six is the genuine boundary.

Four targeted exact rank calculations at \((p,h)=(2,8),(3,18),(4,24),(5,34)\) find zero cokernel after including translation descendants. In each block \(Z_{23}\) alone supplies the remaining rank. They use actual lower layer metrics, not reference adjoints; the [rank note and exact witnesses](../half-witt-rank/README.md) specify the scope. They support a stronger single-defect spanning proposal, but do not prove (6).

The [two-generator cocycle reduction](two-generator.md) gives a finite operator description of the full cohomology using constraints of degrees five and seven. It also explains the third-order operator in \(Z_{23}\). A dimension obstruction shows why its degree-five constraint alone cannot replace the full cohomology problem.

## Remaining metric compatibility

Even complete spanning would only show that the positive-half linear equations determine at most one current Hermitian matrix. The positive Riccati solution \(H_+\) must still be shown to satisfy

\[
Z_{nm}^*H_+=B_{nm}.
\]

The energy identity alone does not provide this compatibility. Its positive solution and the actual nondegenerate metric cannot be identified merely because both spaces have the full FNO dimension. The [variational formulation](metric-compatibility.md) makes the gap precise: the positive Riccati solution is an unconstrained positive-cone minimizer, whereas the half-Witt conditions are additional affine constraints. Thus eventual spanning is a theorem about uniqueness of a compatible metric, not yet a theorem that the compatible metric lies on the positive spectral branch.
