# Bailey transfer recurrence

The [previous Bailey transform](../../signature-identity/qseries/README.md) expresses the Lee–Yang signed-series numerator as

\[
(x)_\infty F(x)=\sum_{n\ge0}(-1)^n x^{n(n+1)}(1-x^{2n+1})P_n(x),
\]

where

\[
P_n(x)=\sum_{j=0}^n
x^{\binom{n-j}{2}}
\frac{(x)_{n+j}}{(x)_{n-j}(x)_j}.
\tag{1}
\]

Here is a second-order finite transfer recurrence for precisely these numerator polynomials, derived by exact telescoping. It supplies a target for grouping the Kent interval chains; the identification of such a grouping remains unproved. No existing signature scan was repeated, and no independent review is claimed.

## Recurrence

For every \(n\ge1\),

\[
\boxed{
\begin{aligned}
(1+x^n)P_{n+1}
={}&(1-x^{2n+1})
\bigl(1+(2+x)x^n+x^{2n+1}\bigr)P_n\\
&+x^{3n-1}(1+x^{n+1})P_{n-1},
\end{aligned}}
\tag{2}
\]

with \(P_0=1\) and \(P_1=2-x^2\). The two initial values and (2) uniquely determine the polynomials over \(\mathbb Q(x)\). Their polynomiality follows from (1), rather than from an assumption about divisibility in (2).

Put \(Q=x^n\). The coefficient multiplying \(P_n\) before division by \(1+Q\) simplifies to

\[
1+(x+2)Q-x(x+2)Q^3-x^2Q^4.
\tag{3}
\]

There is no \(Q^2\) term. The other coefficient is \(Q^3/x+Q^4\). Thus grouping the Kent side into coefficients obeying this two-dimensional transfer, with the two stated initial values and the displayed outer weights, would complete the desired numerator identity. At present this is a precise comparison criterion, not an established grouping.

## Telescoping proof

Let \(t_{n,j}\) denote the summand in (1), set \(Q=x^n\), and define

\[
A_n=\frac{(1-xQ^2)(1+(2+x)Q+xQ^2)}{1+Q},
\qquad
D_n=\frac{Q^3(1+xQ)}{x(1+Q)},
\]

\[
K_n=Q(1+xQ)(xQ^2-1).
\]

For \(1\le j\le n+1\), put

\[
U_{n,j}=K_n x^{\binom{n-j}{2}-j}
\frac{(x)_{n+j-1}}{(x)_{n-j+1}(x)_{j-1}},
\qquad U_{n,0}=0.
\tag{4}
\]

Then the exact summand identity is

\[
t_{n+1,j}-A_nt_{n,j}-D_nt_{n-1,j}
=U_{n,j+1}-U_{n,j},
\qquad 0\le j\le n,
\tag{5}
\]

with \(t_{n-1,n}=0\). To see the algebra directly, write \(y=x^j\). The needed ratios are

\[
\frac{t_{n+1,j}}{t_{n,j}}
=\frac{Q(1-xQy)}{y-xQ},
\qquad
\frac{t_{n-1,j}}{t_{n,j}}
=\frac{x(y-Q)}{Q(1-Qy)},
\]

\[
\frac{t_{n,j+1}}{t_{n,j}}
=\frac{x(y-Q)(1-xQy)}{Q(1-xy)},
\qquad
\frac{U_{n,j}}{t_{n,j}}
=\frac{K_n(1-y)}{(y-xQ)(1-Qy)}.
\]

Consequently \(U_{n,j+1}/t_{n,j}=K_n/Q\). Multiplying (5) by \((y-xQ)(1-Qy)/t_{n,j}\) reduces it to an identity between quadratic polynomials in \(y\). The boundary values in (4) also make it valid at \(j=0,n\), where the intermediate ratios may have removable singularities.

The upper endpoint is

\[
U_{n,n+1}
=K_nx^{-n}\frac{(x)_{2n}}{(x)_n}
=-\frac{(x)_{2n+2}}{(x)_{n+1}}
=-t_{n+1,n+1}.
\]

Sum (5) over \(0\le j\le n\), then include the missing last term of \(P_{n+1}\). Both boundary terms cancel, proving (2). This proof applies for \(n\ge1\); the value \(P_1\) is taken separately from (1).

## Equivalent generating equation

For a possible comparison with a transfer generating function, define \(G(z)=\sum_{n\ge0}P_n(x)z^n\). Equation (2) is equivalent to

\[
\begin{aligned}
&x(1-z)G(z)
+\bigl(1-x(x+2)z\bigr)G(xz)\\
&\quad+\bigl(x^2(x+2)z-x^3z^2\bigr)G(x^3z)
+\bigl(x^3z-x^5z^2\bigr)G(x^4z)\\
&\qquad=1+x+x(1+x)z.
\end{aligned}
\tag{6}
\]

There is no \(G(x^2z)\) term. This follows simply by multiplying (2) by \(z^n\), summing for \(n\ge1\), and inserting the two initial values. It is not yet an equation for Kent's threshold functions; deriving an appropriate combination of those functions with (6) is the remaining resummation step.
