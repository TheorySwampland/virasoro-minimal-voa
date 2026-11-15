# Combined quadratic Schur bound

Status: complete bound retaining the compensating two-current and four-current sectors of both anchors. The [even pair estimate](pair/README.md) supplies the needed analytic tail, proving the parameter-nine even-weight quartic sign for every \(h\ge28\). The [exact finite calculation](finite/README.md) completes the low-weight prefix; the [combined theorem](theorem.md) covers every weight. These results await independent review.

## Anchor sector

In the quartic comparison at \(c=-t\), put

\[
a=\frac{t(t+1)}6,\qquad b=\frac{t(t-2)}3,
\qquad t>2.
\]

Both anchors use the same formal symmetric matrix \(Z\). Give the pair space \(W\) the metric \(\frac12\operatorname{Tr}(ZZ^*)\), with tangent subspace \(U=Z_1D_2\) and normal subspace \(N=U^\perp\).

The two-fermion norm is twice the corresponding two-boson norm. Therefore the combined two-current contribution in \(aH(-2)+bH(1)\) is exactly

\[
(-2a+b)\|Z\|_W^2=-t\|Z\|_W^2.
\]

This identity holds jointly on the quadratic and quartic input spaces, including their cross term.

On the four-current precursor space \(\operatorname{Sym}^2W\), let \(P_{22}\) and \(P_4\) be the two complementary Schur projections. The combined positive operator is

\[
6aP_{22}+3bP_4
=t(t+1)P_{22}+t(t-2)P_4
\succeq t(t-2)I.
\]

The quadratic precursor lies in \(\operatorname{Sym}^2U\). The quartic precursor is the sum of \(Z_1Z_3\) and \(\frac12Z_2^2\), lying in \((U\otimes N)\oplus\operatorname{Sym}^2N\). These occupation sectors are orthogonal before the Gaussian map. Consequently replacing the displayed operator by its coercive lower bound eliminates all quadratic–quartic cross terms in this positive contribution.

## Minimization

Fix an even quasiprimary weight \(h\ge8\), and normalize its quadratic oscillator vector to norm one. Write \(z_2\) for its pair-space image and \(z_4(v)\) for the quartic two-current image. The exact quadratic formula gives

\[
\|z_2\|_W^2=\eta_h
=\frac{144}{(h-3)(h-2)(h+1)(h+2)}.
\]

For a quartic vector \(v\) and a quadratic coefficient \(\alpha\), the combined two- and four-current contribution is bounded below by

\[
t(t-2)|\alpha|^2-t\|\alpha z_2+z_4(v)\|_W^2.
\]

The discarded quartic four-current contribution is nonnegative. If \(t-2>\eta_h\), minimizing in \(\alpha\) and using Cauchy–Schwarz yields

\[
\inf_\alpha\bigl[t(t-2)|\alpha|^2-t\|\alpha z_2+z_4(v)\|^2\bigr]
\ge-t\frac{t-2}{t-2-\eta_h}\|z_4(v)\|^2.
\]

Since the actual two-fermion squared norm of the raw quartic vector is \(2\|z_4(v)\|^2\), the established raw scalar bound gives, for \(h\ge20\),

\[
\text{combined even-sector Schur contribution}
\succeq
-\frac t2\frac{t-2}{t-2-\eta_h}\frac{41}{4}\,g_4.
\tag{1}
\]

This controls the Schur subtraction directly. It uses neither a separate estimate of the corrected two-fermion functional nor a bound on the quartic four-current norm. The raw scalar theorem used in (1) is proved by the [Jacobi tail and exact-prefix argument](../volterra-bound/kernel/README.md).

## Other sector

Retain the positive six-boson contribution together with the negative six-fermion contribution. The [combined six-particle estimate](../odd-quartic-gap/exterior/analytic.md) supplies

\[
\gamma(t)=18+\frac{10}{t+1},
\]

with precursor bound \(\sum_{i<j}\eta(C_{ij})\). The quadratic vector has no six-current component, so the minimization above does not alter this estimate. Discard the remaining positive sectors.

Let

\[
\mathcal R_4=\sum_{i<j}r(C_{ij}),\qquad
\mathcal E_4=\sum_{i<j}\eta(C_{ij}),\qquad
\mathcal P_4=\sum_{i<j}P_{ij},
\]

where \(P_{ij}\) is the lowest-pair projection. Dividing the resulting quartic lower bound by \(a>0\) gives

\[
6(t-2)\bigl((t+1)I-\mathcal R_4\bigr)
-\gamma(t)\mathcal E_4
-\frac3{t+1}\frac{t-2}{t-2-\eta_h}\frac{41}{4}I.
\tag{2}
\]

Eliminating the negative cubic layer at the target charge only increases the quartic form, so positivity of (2) is sufficient.

## Parameter nine

At \(q=9\), \(t=46/3\), and \(\eta_h\le\eta_{20}=4/3927\) for \(h\ge20\). The last term of (2) is bounded above in magnitude by

\[
C_{\rm two}=\frac{115005}{61082}.
\]

If an even-weight pair-projector estimate

\[
\mathcal P_4\preceq(3+\varepsilon)I
\tag{3}
\]

is available, pair-eigenvalue monotonicity gives

\[
\mathcal R_4\preceq
\left(\frac{1011}{70}+\frac{279}{70}\varepsilon\right)I,
\qquad
\mathcal E_4\preceq
\left(\frac{549}{70}+\frac{153}{70}\varepsilon\right)I.
\]

Substitution into (2) leaves the scalar margin

\[
\frac{151841213}{44895270}
-\frac{616608}{1715}\varepsilon.
\]

In particular, \(\varepsilon\le1/120\) suffices, with positive margin

\[
\frac{86640889}{224476350}>0.
\]

The [even pair estimate](pair/README.md) proves the stronger inequality \(\mathcal P_4\preceq(3+1/1000)I\) for every even \(h\ge28\). The resulting margin in (2) is

\[
\frac{16962456097}{5611908750}>0.
\]

This proves the required positive quartic orthogonal layer at parameter nine throughout that infinite range. The [combined theorem](theorem.md) joins this tail to the completed exact calculations through weight 26, including removal of the genuine weight-eight null direction. The even pair proof handles the nonzero disjoint-pair contribution explicitly; it does not import the odd-weight vanishing argument.
