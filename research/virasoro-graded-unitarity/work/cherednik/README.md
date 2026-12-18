# Cherednik metric compatibility

> Local paper files are available in this directory at commit `ba4c7c21285a`.

The rational Cherednik construction supplies a positive form on the same clustering ideal that occurs as a dual PBW layer. Its unitary form is nevertheless different from the canonical Virasoro Schur-complement dual form. The discrepancy occurs at \(q=5\), PBW length two and weight eight, and persists under an arbitrary scalar renormalization of that weight. Thus the existing Cherednik positivity theorem cannot be transferred by the canonical coefficient identification alone.

## Source

Berkesch Zamaere–Griffeth–Sam, *Jack polynomials as fractional quantum Hall states and the Betti numbers of the (k+1)-equals ideal*, [arXiv:1303.4126v2](https://arxiv.org/abs/1303.4126v2), identifies the \(r=2\) clustering space with invariants in a unitary rational Cherednik module. Its introduction explicitly distinguishes this form from the usual Calogero–Moser metric. Section 2 fixes the Dunkl sign convention, and §4 defines the Hermitian form through Dunkl evaluation and identifies the unitary ideal. Author source was retrieved on 2026-11-15 from `https://arxiv.org/src/1303.4126v2` and saved as [berkesch-griffeth-sam-v2.tex](https://arxiv.org/src/1303.4126v2), SHA-256 `c368084689105f483ebb15d3040a9f4672b65378be4a4e751fc6e1db73eb3acc`.

The calculation below uses this actual Cherednik adjoint structure. It does not assume that the unitary form equals an ordinary circular Jack scalar product.

## Canonical comparison

Put \(m=(q-1)/2\). The dual of PBW layer \(p\) has the FNO polynomial model: symmetric polynomials in \(p\) variables vanishing when any \(m\) variables coincide. A polynomial of total degree \(d\) corresponds to conformal weight \(h=d+2p\). The relevant Cherednik coupling is \(c_{\mathrm C}=1/m\), distinct from the Virasoro central charge \(c_q\).

For \(q=5,p=2\), the clustering ideal is

\[
\mathcal I_2=(z-w)^2\mathbb C[z,w]^{S_2}.
\]

In its degree-four subspace, equivalently Virasoro weight eight, use

\[
u=(z-w)^2(z^2+w^2),\qquad v=(z-w)^2zw.
\]

The coefficient identification means that the coefficient of \(z^{a-2}w^{b-2}\) evaluates the corresponding functional on \(L_{-a}L_{-b}\Omega\). The exact canonical Schur-dual matrix already computed in [the kernel work](../kernel/jack/README.md) is

\[
M=\frac1{83886}
\begin{pmatrix}1766&-791\\-791&581\end{pmatrix}.
\]

The induced sign is positive because the PBW length is two.

## Adjoint obstruction

In the Cherednik convention, let

\[
D_i=\partial_i-c_{\mathrm C}\sum_{j\ne i}\frac{1-s_{ij}}{x_i-x_j}.
\]

The unitary form has \(x_i^*=D_i\), so each \(x_iD_i\), and consequently

\[
K=\sum_i(x_iD_i)^2,
\]

is self-adjoint. The sum preserves the symmetric subspace. On a symmetric polynomial it acts as

\[
K=\sum_i(x_i\partial_i)^2
-c_{\mathrm C}\sum_{i<j}\frac{x_i+x_j}{x_i-x_j}
(x_i\partial_i-x_j\partial_j).
\]

At \(c_{\mathrm C}=1/2\), direct polynomial differentiation gives

\[
Ku=14u+6v,\qquad Kv=9v,
\qquad [K]_{u,v}=\begin{pmatrix}14&0\\6&9\end{pmatrix}.
\]

The Virasoro metric fails the required identity:

\[
M[K]-[K]^TM
=\frac{469}{83886}\begin{pmatrix}0&1\\-1&0\end{pmatrix}\ne0.
\]

Equivalently, the two distinct-eigenvalue vectors \(u+\frac65v\) and \(v\) have canonical pairing \(-469/419430\), whereas a Hermitian form making \(K\) self-adjoint must make them orthogonal. Rescaling all of \(M\) at this weight cannot eliminate the defect.

## Actual positive Cherednik matrix

One can also compute the unitary matrix itself without Jack norm formulas. Multiplication by \(\Delta=z-w\) identifies the two-equals ideal with the standard sign module at \(c_{\mathrm C}=1/2\). Indeed

\[
D_i^{(1/2)}(\Delta f)=\Delta D_i^{(-1/2)}f.
\]

Thus evaluate the Dunkl–Fischer form at parameter \(-1/2\) on \(u/\Delta\) and \(v/\Delta\). With \(\|\Delta\|^2=1\), this gives

\[
M_{\mathrm C}=\begin{pmatrix}40&-12\\-12&10\end{pmatrix}.
\]

It is positive definite, with determinant \(256\), and obeys \(M_{\mathrm C}[K]=[K]^TM_{\mathrm C}\). Its off-diagonal-to-lower-diagonal ratio is \(-6/5\), compared with \(-791/581\) for the target. The two positive matrices therefore agree neither exactly nor up to a scalar.

The exact executable calculation is [check.py](check.py); its saved result is [check-output.txt](check-output.txt). Run it with `uv run --with sympy python research/virasoro-graded-unitarity/work/cherednik/check.py`. It uses the previously established target matrix and independently computes the new Dunkl operator and Cherednik matrix.

## Remaining map requirement

This calculation excludes a specific metric identification, not every map between the two vector spaces. A new transform could conjugate the Cherednik form to the target form. To prove the desired theorem, however, that transform must be defined without assuming target positivity and must respect the Virasoro structure and PBW filtration across layers. The character identity and clustering condition determine the vector space but do not determine this transform or its positive comparison operator. No such transform has been obtained here.

The separate AFLT route has an additional issue caused by its auxiliary Heisenberg factor; see [the AFLT note](aflt/README.md).
