# Summability of the clustered pair estimate

The scalar series arising from the jet-exclusion and pair-annihilator estimate converges, with the explicit bound

\[
\sum_{j=1}^{\infty}
r_{2j+4}\frac{(4j+7)(2j+1)}6
\left[1+(2j-1)s_{2j}^2\right]<49,
\tag{1}
\]

where

\[
r_\ell=
\frac{288(\ell^2-\ell-1)}
{(\ell-3)(\ell-2)(\ell-1)\ell(\ell+1)(\ell+2)},
\]

\[
s_{2j}^2=
\frac{\binom{2j}{j}\binom{2j+6}{j+3}}
{\binom{4j+6}{2j+3}}.
\]

Thus, provided the operator reduction to this series is used with its stated normalizations, it yields \(B_p\preceq49pI\) on the clustered sector. This note proves the scalar estimate; it does not make a claim about higher connected cumulants.

## Schmidt coefficient bound

Put \(b_n=4^{-n}\binom{2n}{n}\). The elementary bounds

\[
\frac1{2\sqrt n}\le b_n\le\frac1{\sqrt{3n+1}}
\qquad(n\ge1)
\tag{2}
\]

follow by induction from \(b_{n+1}/b_n=(2n+1)/(2n+2)\). For the lower bound the required squared comparison is

\[
(2n+1)^2\ge4n(n+1).
\]

For the upper bound it is

\[
(2n+1)^2(3n+4)\le4(n+1)^2(3n+1);
\]

the right side minus the left side is \(n\).

Since \(s_{2j}^2=b_jb_{j+3}/b_{2j+3}\), equation (2) gives

\[
s_{2j}^2
\le
\frac{2\sqrt{2j+3}}{\sqrt{(3j+1)(3j+10)}}
\le\frac1{\sqrt{j+1}}.
\tag{3}
\]

The second inequality follows from

\[
(3j+1)(3j+10)-4(2j+3)(j+1)
=j^2+13j-2>0
\qquad(j\ge1).
\]

## Tail estimate

After cancellation, the scalar prefactor in (1) is

\[
R_j=
\frac{48(4j+7)(4j^2+14j+11)}
{(2j+2)(2j+3)(2j+4)(2j+5)(2j+6)}.
\]

It satisfies

\[
R_j<\frac{24}{(j+2)^2}.
\tag{4}
\]

Indeed, cross-multiplication reduces this to positivity of

\[
24j^4+156j^3+358j^2+336j+104.
\]

Combining (3) and (4), the \(j\)-th summand \(T_j\) in (1) obeys

\[
T_j
\le\frac{24}{(j+2)^2}
+\frac{48}{(j+2)^{3/2}}.
\tag{5}
\]

Here \(2j-1\le2(j+1)\) and \(\sqrt{j+1}\le\sqrt{j+2}\) were used. In particular, summing by integral comparison gives the cutoff-free bound

\[
\sum_{j\ge1}T_j
<12+48\sqrt2<80.
\]

For the sharper constant, the first ten terms have the following rational upper bounds:

| \(j\) | Upper bound for \(T_j\) |
| --- | --- |
| 1 | \(36/10\) |
| 2 | \(31/10\) |
| 3 | \(25/10\) |
| 4 | \(21/10\) |
| 5 | \(18/10\) |
| 6 | \(15/10\) |
| 7 | \(13/10\) |
| 8 | \(11/10\) |
| 9 | \(10/10\) |
| 10 | \(9/10\) |

Their sum is \(189/10<19\). Each comparison is an exact rational inequality in binomial coefficients, certified by [series-certificate.py](series-certificate.py). For the remaining terms, (5) and monotonicity give

\[
\sum_{j\ge11}T_j
\le
24\int_{12}^{\infty}x^{-2}\,dx
+48\int_{12}^{\infty}x^{-3/2}\,dx
=2+16\sqrt3<30,
\]

where \(\sqrt3<7/4\). This proves (1).
