# Quartic continuation target

The only remaining degree-four case is [even quasiprimary weight at \(q=7\)](../even-quartic/parameter-seven-target.md). The [Lee–Yang theorem](../quartic/lee-yang-theorem.md), [parameter-nine theorem](../even-quartic/theorem.md), and [large-negative-charge theorem](../quartic/large-q/theorem.md) prove the proposition through filtration degree four at every weight for \(q=5,9\) and odd \(q\ge11\). The [sharp recoupling theorem](../q7-recoupling/README.md) completes odd quasiprimary weights at \(q=7\). These results await independent review. This note retains the exact expansion that exposed the obstacle to directly iterating the cubic proof; the completed cases overcome it using two anchors and certified bounds. Higher filtration degree remains part of the original goal.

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

The [parameter-seven even target](../even-quartic/parameter-seven-target.md) isolates the surviving double-pair channel and its coupling to the kernel of the double-diagonal restriction. The odd-degree recoupling argument does not remove that channel. Retaining positive normal-normal contributions or the favorable cubic Schur correction may control it.

An upper bound for the connected quartic operator, together with control of the unfavorable quadratic Schur subtraction, remains another possible route. A factorization using the full positive-charge Gram matrix would need to preserve the signs of both elimination steps. Any general argument must act on quasiprimary multiplicity spaces and respect the singular-ideal quotient. For higher degree, the [pair bound](../degree-three/next-target.md) already controls the pair part on the Lee–Yang clustering sector by \(\binom p2(29/70)I\); the higher connected terms still need control.

For the Lee–Yang model, the already derived positive two-particle disk density does not simply multiply into the three-particle metric; the [pair-model calculation](../pair-model/README.md) records the discrepancy. A general integral construction therefore needs a connected interaction fixed by the Virasoro identities, rather than additional fitted constants. This remains an alternative to bounding the quartic cumulants.
