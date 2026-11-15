# Obstruction to the direct shifted family

The vacuum Kent–FNO identity remains open. This note rejects a particularly natural way of extending that desired identity to a family whose shift recurrence would prove it. The failed extension is about other highest-weight modules, not a counterexample to the research proposition. The calculation is exact and awaits independent review.

## Candidate family

Fix \(c=-22/5\). For an odd positive integer \(r\), the Kac weight on the \((r,1)\) curve is

\[
h_r=\frac{(5r-2)^2-9}{40}.
\]

The first vanishing curve through this point has degree \(r\). Applying the same threshold comparison and averaging as in the [rational recurrence](../signature-identity/README.md) gives the partition-factor numerator of its irreducible signature:

\[
N_r(x)=\frac12\left[
T_{5r-2}^+-x^rT_{5r+2}^+
+T_{5r-2}^-+x^rT_{5r+2}^-
\right].
\tag{1}
\]

Here the \((r,1)\) crossing sign is \(+1\). The equality-wall labels with positive numerator are \((r+2k,1+5k)\), \(k\ge0\), and those with negative numerator have minimum label \((1,(5r+3)/2)\). Thus the first level is indeed \(r\), and the endpoint orientation is exactly the one used in (1).

Let

\[
A_x(z)=\sum_{p\ge0}\frac{x^{p^2}(-z)^p}{(x)_p},
\qquad G(z)=(z;x)_\infty A_x(z).
\]

The desired vacuum identity is \(N_1(x)=G(x)\). The most direct extension would be

\[
N_r(x)\stackrel{?}=G(x^r).
\tag{2}
\]

Both sides tend coefficientwise to one as \(r\to\infty\), and their first null contribution is \(-x^r\). Moreover, \(G\) satisfies the two-state equation

\[
G(z)=(1-z)G(xz)
-xz(1-z)(1-xz)G(x^2z).
\tag{3}
\]

Equation (3) follows directly from the \(q\)-Airy equation and \((z;x)_\infty=(1-z)(xz;x)_\infty\). If (2) held with a suitable continuous shift family, it would give a simple target for the Kent transfer system. It does not hold.

## Exact failure at the next odd label

Take \(r=3\), for which \(h_r=4\). The relevant thresholds are thirteen and seventeen. The integer recurrence gives

\[
\begin{aligned}
T_{13}^+
&=1-2x^4-2x^5-2x^6-2x^7+O(x^9),\\
T_{13}^-
&=1-2x^3-2x^4-2x^5-2x^6+2x^7+4x^8+O(x^9).
\end{aligned}
\]

The two threshold-seventeen series agree through degree five, so the \(x^3T_{17}\) terms in (1) cancel through degree eight. Hence

\[
N_3(x)=1-x^3-2x^4-2x^5-2x^6+2x^8+O(x^9).
\tag{4}
\]

The coefficient at degree eight can also be isolated without expanding the preceding coefficients. Its direct wall contributions, \((8,1)\) and \((4,2)\), have opposite crossing signs and cancel. The only contributing two-wall chain is

\[
(3,1)\longrightarrow(5,1).
\]

It is present on the minus side, because \(5\cdot3-2=13\) is the included endpoint there, and its next wall satisfies \(5\cdot5-2=23>17\). Each crossing contributes \(-2\), giving \(+4x^8\) on that side and \(+2x^8\) after averaging. No chain of three walls can contribute: after the first level-three crossing, the next possible crossing has level four, and its new threshold exceeds every remaining level-one candidate.

In contrast,

\[
G(x^3)=(x^3;x)_\infty
\sum_{p\ge0}\frac{(-1)^px^{p^2+3p}}{(x)_p}
=1-x^3-2x^4-2x^5-2x^6+x^8+O(x^9).
\tag{5}
\]

For its degree-eight coefficient, the Euler factor's coefficient is zero: the single part eight and the distinct pair \(3+5\) cancel. The second factor has coefficient \(-1\) at degree eight, since its two-particle terms begin at ten. The cross terms \(3+5\) and \(4+4\) each contribute \(+1\), leaving \(+1\).

Therefore

\[
N_3(x)-G(x^3)=x^8+O(x^9)\ne0.
\]

This rules out identifying the complete \((r,1)\) wall family with the most direct shifted \(q\)-Airy numerator. A proof for \(r=1\) must use additional vacuum-specific boundary cancellation or a different transformed family. The finite-band reflection reduction remains valid; this calculation does not rule out a nonlocal folding or connection formula for its physical vacuum functional.

No previously checked vacuum signature scan was repeated. This is a new finite symbolic test of a proposed extension, with its contributing walls explicitly listed.
