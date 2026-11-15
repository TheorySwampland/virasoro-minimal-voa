# Quadratic subtraction functional

Status: complete uniform estimate for the smooth four-variable term introduced by quadratic Schur subtraction. It supplements the [eight-power permanent estimate](mixed-permanent.md). The endpoint-inserted term remains separate.

Use the exact mixed functional of [the double-pair calculation](double-pair/mixed-functional.md), and put \(x=h(h-1)\). The quadratic projection coefficient is

\[
\alpha_h=\frac{P_M(x)}{P_T(x)}
=-\frac{558}{175}\,
\frac{31x^3-248x^2-2988x+5040}
{17x^3-136x^2-300x+504}.
\]

For \(h\ge30\), hence \(x\ge870\), both cubics are positive and \(|\alpha_h|<6\). To prove the latter, subtract the positive numerator from six times the denominator. After the common factor is removed, the required difference is

\[
1050(17x^3-136x^2-300x+504)
-558(31x^3-248x^2-2988x+5040)
=24(23x^3-184x^2+56346x-95130).
\]

At \(x=u+870\), its coefficients are

\[
552,\quad1436304,\quad1247094864,\quad361325406960,
\]

all positive. The two cubics also have positive coefficients after this shift. Thus the functional coefficient satisfies

\[
\left|\alpha_h\frac c2\right|<\frac{204}{7},
\qquad c=-\frac{68}{7}.
\]

For four integration variables, the sharp cycle envelope at permanent parameter four is

\[
d_4(4)=4^4+3\cdot4^3+\frac{41}{12}4^2+\frac{11}{8}4
=\frac{3049}{6}.
\]

The eight-power source has coefficient \(N_Q=6324/245\) and cycle envelope \(d_4(8)=17585/3\). Its [proved normalized squared functional bound](mixed-permanent.md) is \(5/4\). Applying the identical positive-posterior estimate, with only these coefficient and envelope changes, bounds the quadratic subtraction functional by

\[
\frac54
\left(\frac{204/7}{6324/245}\right)^2
\left(\frac{3049/6}{17585/3}\right)^2
=\frac{2277618245}{190190187664}<\frac3{250}.
\]

The normalization here is per oscillator-unit actual clustered double-pair line, including the same retention-factor bound as the eight-power estimate. Restricting the input to the actual double-pair kernel cannot increase the norm.

By the triangle inequality, the two smooth four-variable terms together have norm less than

\[
\sqrt{\frac54}+\sqrt{\frac3{250}}<\frac54.
\]

The last inequality follows, for example, from \(\sqrt{5/4}<9/8\) and \(\sqrt{3/250}<1/8\). Their signs need not be discarded in a sharper calculation, but this uniform bound already leaves ample room for the endpoint term.
