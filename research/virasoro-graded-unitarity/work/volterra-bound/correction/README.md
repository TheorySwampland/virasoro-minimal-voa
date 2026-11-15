# Quadratic correction

Status: complete reduction. Its scalar hypotheses are now proved by the [analytic tail](../kernel/README.md) and [exact finite-prefix certificate](../scalar/certificate.json). Applying the reduction gives the [all-weight Lee–Yang quartic theorem](../../quartic/lee-yang-theorem.md). The combined argument awaits independent review.

## Sufficient scalar estimate

Let \(R_p(h)\) be the squared operator norm, relative to the oscillator metric \(g_p\), of the two-fermion component of a degree-\(p\) Bochner quasiprimary of total weight \(h\). It is a rank-one map at even \(h\), and is zero at odd \(h\). The [scalar recurrence](../scalar/sequence.py) computes these quantities exactly at a specified weight.

The following two bounds suffice to complete the quartic \(c=-2\) comparison on the Lee–Yang hard-core symbol space:

\[
R_3(\ell)\le2\quad\text{for every even }\ell\ge12,
\tag{C3}
\]

\[
R_4(h)\le\frac{41}{4}\quad\text{for every even }h\ge20.
\tag{C4}
\]

These are bounds on the full quasiprimary spaces; no hard-core restriction is required in their statements. Their proofs are recorded in the linked tail and prefix arguments. No separate all-weight formula for the quadratic-corrected quartic functional is necessary.

## Four-fermion component

Use the pair-space metric \(\frac12\operatorname{Tr}\) and the notation of the [sector bound](../../fermion-anchor/sector-bound.md). The Bochner maps \(Z_j\), \(j\ge2\), take values normal to the tangent image \(Z_1D_2\).

Every three-particle subsystem of a hard-core quartic symbol is itself hard-core. Its polynomial is divisible by the three-variable squared Vandermonde, so its lowest possible weight is twelve. Therefore (C3) implies that \(Z_3\), in the pair-space metric, has squared norm at most one on every three-particle component occurring here.

The four-fermion component of the quartic Gaussian jet is the sum of the terms \(Z_1Z_3\) and \(\frac12Z_2^2\). Their bosonic precursors are orthogonal: the first has one tangent and one normal particle, whereas the second has two normal particles. The first precursor has squared norm at most \(4g_4\). The second has squared norm at most \(3\eta_6^2g_4\), where \(\eta_6=3/14\). These factors follow from the coherent kernels

\[
AQ_3\le A\frac{A^3}{6}=4g_4,
\qquad
\frac12Q_2^2\le\frac12\left(\eta_6\frac{A^2}{2}\right)^2=3\eta_6^2g_4.
\]

The two-particle exterior Gaussian map has squared operator norm six in the \(\frac12\operatorname{Tr}\) convention. Equivalently, in the Hilbert–Schmidt convention its nonzero squared singular value is \(3/2\): the principal minor \(x_1x_2-u_{12}^2/2\) has Fock norm squared \(1+1/2=3/2\), and its image is the multiplicity-one Schur module of shape \((2,2)\).

Consequently the positive four-fermion component of a hard-core quartic vector satisfies

\[
\|v_{[4]}\|^2\le P\,g_4(v,v),
\qquad
P=6\left(4+3\left(\frac3{14}\right)^2\right)=\frac{2433}{98}.
\]

## Exact Schur identity

Fix an even weight \(h\ge20\), and normalize the quadratic quasiprimary to have oscillator norm one. Write \(q_-\) and \(q_+\) for its two- and four-fermion components, with positive norm magnitudes

\[
n_h=\|q_-\|^2
=\frac{288}{(h-3)(h-2)(h+1)(h+2)},
\]

\[
\tau_h=\|q_+\|^2
=4-\frac{288}{(h-3)(h-1)h(h+2)}<4.
\]

Its Shapovalov norm at \(c=-2\) is

\[
a_h=\tau_h-n_h=4-2r_h>0.
\]

The two-fermion quasiprimary space at this weight is one-dimensional. Choose unit vectors along \(q_-\) and \(q_+\), and write a quartic vector's two- and four-fermion components as \(\alpha\) and \(\beta q_+/\sqrt{\tau_h}+w\), respectively, with \(w\perp q_+\). The quadratic Schur complement of their signed form is exactly

\[
\|w\|^2-
\frac{|\sqrt{\tau_h}\,\alpha-\sqrt{n_h}\,\beta|^2}{a_h}.
\]

This follows by minimizing the signed norm of \(v+\lambda q\) over \(\lambda\); the coefficient of \(|\lambda|^2\) is \(a_h>0\). It is preferable to bounding the corrected negative two-fermion sector alone, because it retains the compensating positive four-fermion contribution.

For oscillator-unit \(v\), (C4) gives \(|\alpha|\le\sqrt{41/4}\), and the preceding four-fermion bound gives \(|\beta|\le\sqrt P\). Monotonicity of the explicit quadratic functions implies

\[
n_h\le n_{20}=\frac8{3927},
\qquad
a_h\ge a_{20}=\frac{1490744}{373065}.
\]

The Schur complement is therefore bounded below by

\[
-\frac{\left(\sqrt{41}+\sqrt{(8/3927)(2433/98)}\right)^2}{1490744/373065}>-11.
\]

The last inequality is exact. Setting \(b=3244/64141\) and \(d=11a_{20}-41-b=53098891/18280185>0\), it is equivalent to \(d^2>164b\), whose difference is

\[
\frac{47767218086281}{334165163634225}>0.
\]

## Quartic implication

The six-fermion negative contribution is already bounded below by \(-216/7\) times the oscillator form. The eight-fermion contribution is positive. Combining these facts with the exact even-sector Schur estimate yields

\[
Q_{\mathrm{even}}(-2)>-\left(11+\frac{216}{7}\right)I
=-\frac{293}{7}I.
\]

The [two-anchor comparison](../../quartic/comparison/README.md) permits the weaker bound \(-7344/175\), and

\[
-\frac{293}{7}=-\frac{7325}{175}>-\frac{7344}{175}.
\]

Thus (C3) and (C4) close the quartic Lee–Yang anchor with a rational margin of \(19/175\). Their separate all-weight proofs supply these hypotheses; the finite prefix alone would not suffice.
