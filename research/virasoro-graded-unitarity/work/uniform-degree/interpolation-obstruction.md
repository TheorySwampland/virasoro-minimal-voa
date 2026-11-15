# Limitation of positive-anchor interpolation

The successful quartic two-anchor identity cannot be extended to arbitrary polynomial degree by simply adding more positive-weight anchors and retaining only the two highest coefficients. This is an elementary moment obstruction to that particular template, not an obstruction to the research proposition or to coefficient-specific operator arguments.

## Template

Consider an arbitrary Hermitian matrix polynomial

\[
H(c)=\sum_{k=1}^{p}c^kH_k
\]

and a nonzero target charge \(c_0\). Suppose an identity is to express \(H(c_0)\) as a combination \(\sum_i a_iH(c_i)\), with \(a_i\ge0\), plus a remainder depending only on \(H_{p-1},H_p\). Equality for arbitrary lower coefficient matrices requires

\[
\sum_i a_ic_i^k=c_0^k\qquad(1\le k\le p-2).
\]

At degree four these are only the first two moments, and the nontrivial two-anchor construction works.

## Degree five

For \(p\ge5\), the second and third moments imply that

\[
b_i=\frac{a_ic_i^2}{c_0^2}\ge0,
\qquad \sum_i b_i=1,
\qquad \sum_i b_ic_i=c_0.
\]

Thus the target must lie in the convex hull of the nonzero anchors with positive weight. In particular, no such identity can extrapolate to a charge more negative than every anchor, as the quartic identity does with \(-2\) and \(1\).

## Degree at least six

For \(p\ge6\), the fourth moment additionally gives

\[
\sum_i b_ic_i^2=c_0^2,
\qquad \sum_i b_i(c_i-c_0)^2=0.
\]

Every nonzero anchor contributing positive weight must therefore equal \(c_0\). Anchors at zero contribute nothing to a polynomial with zero constant term. The resulting interpolation is trivial.

The conclusion assumes a universal polynomial identity and nonnegative anchor weights. It does not exclude using special relations among the actual coherent-kernel coefficients, retaining more controlled coefficients in the remainder, comparing signed Gaussian sectors separately, or proving a direct operator-norm bound. The uniform-degree route uses the last option rather than this interpolation template.
