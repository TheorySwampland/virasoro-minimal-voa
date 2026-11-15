# Localization test for the negative-feature bound

Status: an exact orthogonal-block model has exponentially growing negative mass relative to the exterior reference. In that model the relevant local null ideal cannot remove the mass at the prescribed length. This does not yet give a counterexample in the single Virasoro VOA: convergence of the actual null projections to the local tensor ideal has not been established. An explicit Hilbert-space example below shows why decay of connected kernels alone cannot fill this gap. No old comparison calculation was rerun.

## Pair profile

Use the Yang–Lee weight-six quasiprimary

\[
v=L_{-4}L_{-2}\Omega-\frac58L_{-3}^2\Omega+\frac5{14}L_{-6}\Omega.
\]

The [fermion-anchor expansion](../../fermion-anchor/kernel.md) gives its one-color reference norm \(Q(v)=81/4\) and its negative two-current magnitude at exponent \(a=1\) equal to \(135/56\). At the actual determinant exponent \(a=11/5\), the matrix-degree-one feature metric is multiplied by \(a\). Every matrix-degree-two channel is positive at this exponent. Therefore the canonical negative magnitude of this pair profile is

\[
N(v)=\frac{11}{5}\frac{135}{56}=\frac{297}{56},
\qquad \frac{N(v)}{Q(v)}=\frac{11}{42}.
\tag{1}
\]

This is already the reduced negative norm for this particular layer. The lower-length space belongs to the global \(D_2\) tower, and the length-two null space belongs to the \(D_4\) tower. The quasiprimary profile and each of its matrix-degree components belong to \(D_6\), so both lower elimination and Hilbert null removal leave them unchanged. Orthogonality here is for the positive ambient discrete-series Hilbert form, not inferred from Shapovalov positivity.

The established pair comparison gives

\[
\frac{H(v)}{Q(v)}=\frac{341}{70}.
\]

Thus its positive feature magnitude and total absolute feature magnitude are

\[
\frac{B(v)}{Q(v)}=\frac{539}{105},\qquad
\frac{A(v)}{Q(v)}:=\frac{B(v)+N(v)}{Q(v)}=\frac{1133}{210}.
\tag{2}
\]

The identities (1)–(2) use already derived pair formulas. They are not new finite-weight tests.

## Absolute features do not literally factor

For orthogonal one-particle blocks \(\mathcal H=\bigoplus_{i=1}^r\mathcal H_i\), the signed determinant factorizes exactly on block-diagonal matrices:

\[
\det(I-ZW^*)^a
=\prod_{i=1}^r\det(I-Z_iW_i^*)^a.
\]

The canonical absolute feature metric is obtained by taking the absolute values of the global symmetric-matrix Schur coefficients. This operation need not factor under the block decomposition. For instance, at \(a=11/5\), the block monomial \(z_1^2z_2^2\) has a nonzero global degree-four Cartan component with negative coefficient. Each one-dimensional degree-two factor has positive corrected coefficient. The global absolute norm is therefore strictly larger than the product absolute norm in this example.

There is nevertheless a useful one-sided inequality. Let \(D\) be the signed coefficient operator on the matrix-polynomial Fischer space, diagonal on global Schur summands, and let \(I\) be the isometric inclusion of the block-diagonal polynomial space. Then

\[
\boxed{\qquad I^*|D|I\succeq|I^*DI|
=\bigotimes_{i=1}^r|D_i|.\qquad}
\tag{3}
\]

This particular compression inequality follows from multiplicity freedom, not from a general operator inequality for absolute values. Under \(\prod_iU(\mathcal H_i)\), the block polynomial algebra is a multiplicity-free sum of tensor products of local symmetric-matrix Schur modules. On any such product module, every compressed global Schur projection is a scalar \(b_\lambda\ge0\), with \(\sum b_\lambda=1\). The two sides of (3) therefore compare \(\sum|c_\lambda|b_\lambda\) with \(|\sum c_\lambda b_\lambda|\), and the scalar triangle inequality applies. This proves (3) in finite truncations and hence for every finite jet.

Consequently the raw absolute norm of a product of the pair profiles is at least the product of their local absolute norms, although equality is not justified.

## Exact tensor-model growth

Consider \(r\) independent copies of the local vacuum representation, with additive Virasoro length and independent global conformal groups. Give each one-particle copy an orthogonal block in the Gaussian feature space. Let \(v^{\otimes r}\) be the product of the weight-six pair profiles. Its length is \(p=2r\).

The reference and signed determinant forms factorize, so

\[
Q_r(v^{\otimes r})=Q(v)^r,\qquad
H_r(v^{\otimes r})=H(v)^r.
\]

By (3), its absolute feature norm is at least \(A(v)^r\). Hence its raw negative magnitude obeys

\[
\frac{N_r(v^{\otimes r})}{Q_r(v^{\otimes r})}
\ge\frac12\left[
\left(\frac{1133}{210}\right)^r
-\left(\frac{341}{70}\right)^r\right].
\tag{4}
\]

Neither the lower-filtration projection nor the local tensor null ideal changes this profile. Here is the length argument. Each factor lies in the independent global type \(D_6\), which first occurs at local length two. Thus \(D_6^{\otimes r}\) cannot occur at total length below \(2r\). At local length at most two, the only null tower is \(D_4\); a local null vector of quasiprimary weight six requires at least length three. A tensor-ideal null vector in the type \(D_6^{\otimes r}\) would therefore require length at least \(3+2(r-1)=2r+1\). It is absent in the allowed length-\(2r\) prefix.

The positive ambient metric is invariant under the independent global groups, so the profile is Hilbert-orthogonal to all other independent global types. The local null projection therefore removes nothing from it. Formula (4) is consequently a reduced-negative lower bound in this exact tensor model. Its right side grows exponentially and exceeds every polynomial in \(p=2r\).

This model uses independent local Virasoro copies. It has not been identified with a limit of the actual null-optimized single-VOA feature maps. Treating it as such without the following missing step would be an unjustified counterexample claim.

## What a single-VOA localization argument needs

One may translate \(r\) pair profiles by global \(SU(1,1)\) transformations whose disk localization regions separate. The available estimates \(R_j(h)\to0\) for each fixed connected normal map are relevant to decoupling mixed finite jets. The exterior reference also has a natural orthogonal-block limit.

However the required conclusion concerns the actual null projection, not merely a finite list of connected jets. If \(X_{0,R}\) is the lower-eliminated feature of a proposed separated profile, before null removal, the exact reduced negative norm is

\[
\|(I-P_{N_{-,R}})P_-X_{0,R}\|^2
=\|P_-X_{0,R}\|^2-\|P_{N_{-,R}}P_-X_{0,R}\|^2.
\tag{5}
\]

Here the projection uses the full actual singular subspace in the filtration prefix. A raw lower bound controls only the first term in (5). To transfer (4), one must show that the second term disappears on the separated \(D_6^{\otimes r}\) profile, or otherwise bound it by a sufficiently small fraction. In geometric terms one needs the upper limiting inclusion for the actual negative null subspaces, not just convergence of selected null generators. The expected limiting subspace would be the local tensor null ideal used above.

For disproving a uniform polynomial bound, this convergence need only be proved separately for each fixed \(r\). After choosing \(r\) large, the separation may be taken as large as needed. No estimate uniform in both \(r\) and separation is logically required. Nevertheless the fixed-\(r\) null-projection assertion is not supplied by the known normal-map decay. Near-linear dependence among localized null generators can make their normalized combinations retain a finite projection even when the individual mixed terms tend to zero.

There is a simple Hilbert-space warning: the two generators \(u\) and \(u+\epsilon w\), with \(u\perp w\), converge to the same vector as \(\epsilon\to0\), but for every \(\epsilon\ne0\) their span contains \(w\). Their orthogonal projection therefore does not converge to the projection onto the span of the limiting generators. Bounds on the generator maps without a suitable lower singular-value or subspace-convergence estimate do not prevent this behavior.

## Null optimization can erase raw growth

An exact Krein example shows that preservation of signed norms, together with large raw negative norms, gives no positive lower bound after null optimization. Let \(B>N>0\), take orthonormal positive vectors \(e,f\), a negative unit vector \(g\), and set

\[
v=\sqrt B\,e+\sqrt N\,g,
\]

\[
n=\sqrt{N/B}\,e+\sqrt{1-N/B}\,f+g.
\]

Then \(n\) is null and Krein-orthogonal to \(v\). On the span of \(v,n\), the radical is precisely the line spanned by \(n\), and the quotient norm of \(v\) is \(B-N>0\). But the negative projection of the null line is the entire line spanned by \(g\). The canonical Hilbert null-graph removal therefore sends the negative part of \(v\) to zero, while preserving its signed norm.

For each \(r\), one may choose

\[
B=\frac{A(v_0)^r+H(v_0)^r}{2},\qquad
N=\frac{A(v_0)^r-H(v_0)^r}{2}
\]

with any positive pair data \(A(v_0)>H(v_0)\). This realizes exponentially growing raw negative mass and exactly factorized signed scalar norms, yet the reduced negative mass is zero. It is not a construction of Virasoro singular vectors. It proves that those scalar and finite-jet facts alone cannot force the desired lower bound.

## Scope

The exact tensor model supplies a concrete exponential obstruction that would refute \(F_-^*F_-\preceq Cp^2Q\) if its null-projection limit were proved for separated profiles in the single VOA. The known local pair data and connected-map decay do not presently prove that limit. Conversely, the Krein example shows that the polynomial criterion is not refuted by raw tensor growth alone.

The decisive unresolved issue is whether the actual singular ideal admits normalized mixed null vectors that survive this localization limit beyond the local tensor ideal. No bound or counterexample for the proposed polynomial estimate is claimed by this batch.
