# Positive-half constraint

Status: exact linear defect and uniqueness reduction at a fixed new weight. The spanning and compatibility statements identified at the end remain unproved. These constraints are distinct from the redundant length-changing components of the null energy identity.

## Linear equation

Assume corrected metrics at all smaller weights have been fixed and are positive, and fix a layer \(E_{p,h}\). Let \(H=H_{p,h}\) be its unknown Hermitian metric. In the notation of the [spectral reduction](../energy/spectral-reduction.md),

\[
C_n=-H_{p-1,h-n}^{-1}E_n^*H.
\]

The length-lowering part of the positive-half Virasoro relation is

\[
[A_n,C_m]+[C_n,A_m]=(n-m)C_{n+m},\qquad n,m>0.
\tag{1}
\]

Terms in which \(C\) acts after a positive \(A\) involve a lower-weight metric and are already known. Multiplying (1) by the lower target metric gives

\[
\boxed{\qquad Z_{nm}^*H=B_{nm},\qquad}
\tag{2}
\]

where

\[
Z_{nm}=-E_mA_{-n}+E_nA_{-m}+(n-m)E_{n+m}:
E_{p-1,h-n-m}\longrightarrow E_{p,h},
\]

\[
B_{nm}=E_n^*H_{p,h-m}A_m-E_m^*H_{p,h-n}A_n.
\]

All \(A_{-n}\) in \(Z_{nm}\) act in length \(p-1\), at weights strictly below \(h\), so they are fixed by the lower data. The displayed adjoints are ordinary matrix adjoints in the chosen coordinates; the intervening lower metrics have already been included. Thus (2) is genuinely linear in the current \(H\).

The \(A\)-\(A\) part of the positive half is fixed algebraically, and the \(C\)-\(C\) part follows from commutativity of the adjoint creation maps. Equation (1) is the separate compatibility condition; it must not be declared automatic from those two facts.

## Uniqueness space

Let

\[
\mathcal Z_{p,h}=\operatorname{span}_{n,m>0}\operatorname{im}Z_{nm}.
\]

If two Hermitian matrices \(H,H'\) satisfy (2), their difference obeys

\[
Z_{nm}^*(H-H')=0,
\qquad
(H-H')Z_{nm}=0.
\]

Hence the difference is supported on the orthogonal complement of \(\mathcal Z_{p,h}\). In particular, \(\mathcal Z_{p,h}=E_{p,h}\) implies uniqueness. This is an exact reduction, not a rank assertion based on finite examples.

For \(n=1\), use \(E_1=0\), \(A_{-1}=D\), and \([D,E_m]=(m-1)E_{m+1}\). Then

\[
Z_{1m}=-E_mD-(m-1)E_{m+1}=-DE_m.
\]

The creation maps span each positive-length layer, so these images span \(DE_{p,h-1}\). Global descendants are therefore already covered. The unanswered spanning question concerns only quasiprimary classes and the images with \(n,m\ge2\).

At the first possible weight \(h=p(p+1)\), the lower same-length spaces vanish. Consequently \(B_{nm}=0\). If the actual filtration restrictions have been made nondegenerate by the lower-weight energy lemma, the actual invertible \(H\) in (2) forces every \(Z_{nm}=0\) there. The energy equation then selects the positive metric because its \(T\) term vanishes. This explains why the boundary case is different from the later spanning problem.

## Half-Witt cyclicity of the full symbol algebra

There is a separate full-FNO statement about the known \(A_n\) operators. It does not by itself settle the \(Z\)-image question.

The restricted dual of the Yang–Lee length-\(p\) space is \(\Delta(z)^2\operatorname{Sym}_p\). Put \(p_k=\sum_i z_i^k\). After dividing out \(\Delta^2\), the transpose of \(A_n\), for \(n\ge1\), is

\[
\mathscr A_n
=\sum_{k\ge1}k p_{n+k}\frac{\partial}{\partial p_k}
+(2p+n+1)p_n+\sum_{k=1}^{n-1}p_kp_{n-k}.
\tag{3}
\]

For example, the pair interaction in the differential formula contributes

\[
2\sum_{i<j}\frac{z_i^{n+1}-z_j^{n+1}}{z_i-z_j}
=\sum_{k=0}^np_kp_{n-k}-(n+1)p_n,
\]

with \(p_0=p\), which proves (3).

In the algebra of symmetric functions in infinitely many variables, (3) is the negative Virasoro half of the Feigin–Fuchs boson with

\[
a_{-n}=\sqrt2p_n,\quad a_n=\frac n{\sqrt2}\frac{\partial}{\partial p_n},
\quad \kappa=-\frac1{\sqrt2},\quad a_0=\sqrt2(p+1).
\]

These choices have the standard Heisenberg normalization \([a_n,a_{-n}]=n\). The mode formula is

\[
L_{-n}=\sum_{k\ge1}a_{-n-k}a_k
+\frac12\sum_{k=1}^{n-1}a_{-k}a_{-(n-k)}
+(a_0+\kappa(1-n))a_{-n}.
\]

The resulting central charge is \(-5\), and the highest weight is \(p(p+1)\). This auxiliary boson describes the half-Witt symbol action, not the original \(c=-22/5\) VOA.

The free-field determinant of the Verma-to-Fock map is the product of the factors \(\alpha-\alpha_{r,s}\), with positive \(r,s\). This criterion is proved in Tsuchiya–Kanie, [*Fock Representations of the Virasoro Algebra—Intertwining Operators*, Proposition 2.7 and Corollary 2.8](https://ems.press/content/serial-article-files/42320). In the convention above, the screening charges are \(\alpha_+=\sqrt2\varphi\), \(\alpha_-=-\sqrt2/\varphi\), where \(\varphi=(1+\sqrt5)/2\), and

\[
\alpha_{r,s}
=\frac{(1-r)\alpha_++(1-s)\alpha_-}{2}
=\frac{(s-r)\varphi+1-s}{\sqrt2}.
\]

None equals \(a_0=\sqrt2(p+1)\): irrationality would force \(r=s\), followed by \(r=-2p-1\), impossible for positive \(r,s\). Thus the ground-vector map is invertible in every degree, and the infinite symmetric-function module is generated from one by the operators (3).

Specialization to \(p\) variables commutes with (3), since its first-order part is \(\sum_i z_i^{n+1}\partial_i\), and the remaining terms are multiplication by symmetric functions. It follows that \(\operatorname{Sym}_p\) is also generated from one. Dually,

\[
\bigcap_{n>0}\ker(A_n:E_{p,h}\to E_{p,h-n})=0
\quad\text{when }h>p(p+1).
\tag{4}
\]

The only simultaneous positive-half primitive is the first-weight line. In the positive-metric induction, (4) makes the Riccati matrix \(T\) strictly positive at every later weight. It does not choose between its positive and negative spectral roots.

## Remaining selector

A possible induction through the actual Yang–Lee filtration would require both of the following new statements:

* The images of \(Z_{nm}\), after including global descendants, span every layer above its first weight.
* The positive Riccati solution \(H_+\) satisfies the linear compatibility equations (2).

If established, they would identify the actual nondegenerate metric with \(H_+\) at each later weight; the first-weight sign is supplied by the energy equation. The half-Witt cyclicity (4) concerns the known \(A_n\), not these two assertions, and is not being substituted for them.
