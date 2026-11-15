# Quartic continuation target

Degree four is complete at every weight for every odd \(q\ge5\), pending independent review. The [Lee–Yang theorem](../quartic/lee-yang-theorem.md), [parameter-seven theorem](../q7-even-sector/theorem.md), [parameter-nine theorem](../even-quartic/theorem.md), and [large-negative-charge theorem](../quartic/large-q/theorem.md) cover all model parameters. This note retains the exact expansion that exposed the obstacle to directly iterating the cubic proof; the completed arguments overcome it using two anchors, recoupling estimates, and exact certificates. The remaining research frontier is filtration degree \(p\ge5\).

## Exact expansion

Use the real equivariant coordinates of the [cumulant reduction](../triple-form/cumulant.md), in which

\[
K_c=\exp(cF),\qquad F_{11}=A,\qquad F_{1j}=F_{j1}=0\quad(j\ge2).
\]

Write \(F_{ab}\) for the component of bidegree \((a,b)\). Coefficient extraction gives the exact quartic diagonal kernel

\[
S_c|_{U_4}
=\frac{c^4}{24}A^4
+\frac{c^3}{2}A^2F_{22}
+c^2\left(AF_{33}+\frac12F_{22}^2\right)
+cF_{44}.
\]

The mixed kernels are

\[
S_c(U_2,U_4)=cF_{24},\qquad
S_c(U_3,U_4)=cF_{34}+c^2AF_{23}.
\]

These formulas follow by collecting bidegrees in the exponential; there are no omitted terms involving a linear argument because those cumulants vanish. Relative to the positive oscillator form \(g_4=A^4/24\), the coefficient of \(c^3\) is the sum of the six pair operators \(r(C_{ij})\), by the same polarization argument as in degree three.

## Sign issue

On a fixed quasiprimary weight, first remove the degree-two layer, then the degree-three layer. If \(H_2\) is the quadratic form, \(Q_3\) its cubic Schur complement, and \(X,Y\) the corresponding quartic cross blocks after the first elimination, the quartic Schur form has the pattern

\[
Q_4=H_4-X^*H_2^{-1}X-Y^*Q_3^{-1}Y.
\]

At the allowed negative charges, the already proved signs make the second term nonpositive and the third nonnegative. At weights with genuine null vectors, these inverses are taken on the established simple-quotient layers; a universal-family formula needs the null directions removed explicitly.

The positive \(c=1\) Fock form bounds \(F_{44}\) from below by the negative of the other three terms at \(c=1\). Multiplication by \(c=-t\) reverses that inequality. It therefore supplies an upper bound, whereas quartic positivity needs a lower bound. Reusing the cubic comparison without addressing this reversal would be invalid.

## Next mechanism

The [parameter-seven channel analysis](../even-quartic/parameter-seven-target.md) isolated the surviving double-pair channel and its coupling to the kernel of the double-diagonal restriction. The [completed theorem](../q7-even-sector/theorem.md) combines an analytic even-weight tail from weight 68 with exact finite certificates and the odd-weight recoupling argument. The double-pair distinction remains relevant when adapting the method to higher filtration degree.

A general continuation must control higher connected operators and the signs of the intervening Schur eliminations on quasiprimary multiplicity spaces, while respecting the singular-ideal quotient. A factorization using the full positive-charge Gram matrix is another possible mechanism. The [pair bound](../degree-three/next-target.md) already controls the pair part on the Lee–Yang clustering sector by \(\binom p2(29/70)I\); the higher connected terms still need control.

For the Lee–Yang model, the already derived positive two-particle disk density does not simply multiply into the three-particle metric; the [pair-model calculation](../pair-model/README.md) records the discrepancy. A general integral construction therefore needs a connected interaction fixed by the Virasoro identities, rather than additional fitted constants. This remains a possible route beyond degree four.
