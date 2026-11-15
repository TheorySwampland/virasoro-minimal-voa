# All-weight Lee–Yang positivity through degree four

**Status: complete argument with an exact finite arithmetic certificate, pending independent review.** For \(q=5\), the specified filtration restrictions are nondegenerate and have the required alternating layer signs at every conformal weight through degree four. Higher filtration degree and the full research proposition remain unresolved.

## Statement

Let \(V_5=L(-22/5,0)\), with the conjugation, filtration, and form \(B_h\) fixed in the research input. For every \(h\ge0\) and \(0\le p\le4\), the restriction of \(B_h\) to \(G_pV_5\cap V_{5,h}\) is nondegenerate. Its successive orthogonal layer has sign \((-1)^p\). Consequently the corrected form using these first five layers is positive definite on \(G_4V_5\cap V_{5,h}\).

## Scalar bound

Let \(R_j(h)\) be the squared two-fermion map norm on the full degree-\(j\) Gaussian quasiprimary symbol space, normalized as in the [Volterra functional](../fermion-anchor/volterra/README.md). The two uniform estimates are

\[
R_3(h)<2\quad(h\ge12),\qquad R_4(h)<41/4\quad(h\ge20).
\]

At odd quasiprimary weights the maps vanish. At even weights the [Jacobi tail theorem](../volterra-bound/kernel/README.md) proves these bounds for \(h\ge58\) and \(h\ge212\), respectively. It retains the quasiprimary projection exactly, converts the integral to one fixed positive simplex density, and bounds its Jacobi projection through a pointwise nonnegative posterior kernel.

The remaining finite ranges are covered by the [exact scalar certificate](../volterra-bound/scalar/certificate.json), using the generator and derivation in the [scalar record](../volterra-bound/scalar/README.md):

| Map | Required finite range | Exact maximum |
| --- | --- | --- |
| Cubic | Even \(12\le h\le56\), 23 weights | \(1239262/875875<2\), at \(h=12\) |
| Quartic | Even \(20\le h\le210\), 96 weights | \(174240121771981/17331260596650<41/4\), at \(h=20\) |

The certificate checks these finite inequalities and records the data hashes. The analytic tail, rather than extrapolation of the table, covers every larger weight. Its rational endpoint certificate is linked in the tail note. These parts together prove the uniform scalar bounds.

## Negative-charge anchor

The [cluster quotient](../fermion-anchor/cluster-quotient.md) identifies the actual degree-four associated-graded quotient of \(V_5\) with \(\mathcal K_4=\Delta^2\mathbb C[z_1,z_2,z_3,z_4]^{\mathfrak S_4}\). Its first weight is twenty. Use its positive oscillator form \(g_4\) as the reference norm.

At an even quasiprimary weight, remove the quadratic quasiprimary from the joint quadratic/quartic form at \(c=-2\), and write the resulting quartic form as \(Q(-2)\). The [quadratic-correction argument](../volterra-bound/correction/README.md) uses the proved scalar bounds to show that its combined two- and four-fermion contribution is strictly greater than \(-11g_4\). It retains the compensating positive four-fermion contribution during this subtraction.

The [six-fermion estimate](../fermion-anchor/sector-bound.md) is uniformly \(-216g_4/7\), and the eight-fermion contribution is nonnegative. Hence

\[
Q(-2)>-\frac{293}{7}g_4=-\frac{7325}{175}g_4.
\]

At odd quasiprimary weights the two-fermion component and quadratic lower line vanish, giving the stronger bound \(-216g_4/7\). Thus the displayed weaker bound suffices in both parities.

## Lee–Yang comparison

Normalize \(g_4=I\). The [two-anchor identity](comparison/README.md), ordinary positivity at \(c=1\), and the cluster pair estimate \(\mathcal R_4\preceq87I/35\) imply

\[
Q(-22/5)\succeq\frac{99}{25}\left(\frac{7344}{175}I+Q(-2)\right)
>\frac{1881}{4375}I>0.
\]

Here \(Q\) is the quartic form after quadratic subtraction; at odd weights it is the raw quartic form. Removing the cubic quasiprimary layer adds a positive-semidefinite correction, since that layer is negative definite in the simple quotient by the [all-weight cubic theorem](../degree-three/theorem.md). Lower genuine null vectors have zero pairing with every state and have already been quotiented out.

The quartic Schur form is therefore positive definite on the complete cluster model of the symbol quotient. Together with lower-degree nondegeneracy, this proves nondegeneracy and the positive quartic sign on every quasiprimary filtration step. Below weight twenty there is no new quartic layer.

The compatible global-conformal decomposition has positive translation multipliers, so the conclusion extends to all weight spaces. The [form reduction](../form/form-reduction.md) transfers it from \(S\) to the prescribed \(B_h\), completing the theorem.

## Scope

This proof covers every weight but only \(q=5\) and \(p\le4\). It uses a finite exact scalar computation as part of a proof with an analytic tail. It does not infer an infinite statement from a finite matrix scan, and it does not construct the higher-degree splitting required by the full proposition.
