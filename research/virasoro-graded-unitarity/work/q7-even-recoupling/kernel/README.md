# Even mixed-spin kernel bound

**Status: complete quadratic-form bounds on the mixed-spin space, not independently reviewed.** Let

\[
\mathcal U_N=(X-z)^2(X-w)^2(z-w)^2
\mathbb C\!\left[X-\frac{z+w}{2},(z-w)^2\right]_{N-6}
\subset D_4\otimes\operatorname{Sym}^2D_2,
\]

where \(N\ge6\) is even and the subscript uses degrees one and two on the displayed generators. Write \(T_N\) for the quadratic-form compression of \(K_z+K_w\) to this space. The operators and the polynomial norm are those of [the mixed-spin reduction](../../odd-quartic-gap/pair/README.md).

The proved bounds are

| Bound on \(T_N\) | Even degree range |
| --- | --- |
| \(T_N\prec1/3\) | Every \(N\ge6\) |
| \(T_N\prec3/10\) | Every \(N\ge12\) |
| \(T_N\prec9/32\) | Every \(N\ge22\) |
| \(T_N\prec253/900=5/18+1/300\) | Every \(N\ge22\) |

No invariance of \(\mathcal U_N\) under \(K_z+K_w\), or of the original even quartet kernel under its pair sum, is assumed. In particular these statements do not identify the actual even quartet operator with \(I+2T_N\): the double-pair line and its projection remain part of that separate problem.

## Uniform tail

The [exact even Racah argument](formula/README.md) proves the bounds \(3/10\) from degree 14 onward and both stronger constants from degree 22 onward. It uses the same diagonal channels \(R_j=(-1)^j(4)_j/(8)_j\), with the even signed overlap and moment. In particular, if \(x=N(N+15)\),

\[
C_{22}=\frac{119750400(18x^2-1809x+40898)}{(N+2)_{12}},
\]

\[
M_1=\frac{33264000(5x^2-925x+30082)}{(N+2)_{12}},\qquad
M_2=\frac{16800(3543x^2+163350x+1116752)}{(N+2)_{12}}.
\]

For a target \(\lambda\), the single adverse channel has coefficient \(-d\), where \(d=5/9-\lambda\). The symmetry relation and weighted Cauchy–Schwarz reduce positivity to

\[
\sum_{j=3}^N\frac{C_{2j}^2}{\lambda-2R_j}
<\frac{(1-C_{22})^2}{d}.
\]

Keeping channels three through five exactly and bounding the remaining resolvent using its first two signed moments produces an explicit rational function. Its degree-30 numerator has all 31 coefficients positive after \(N=2(u+7)\) for \(\lambda=3/10\), and after \(N=2(u+11)\) for \(\lambda=9/32\) and \(253/900\). Thus the tail statements cover every larger even degree, without extrapolation. The full coefficient records are in [formula/retuned-tail.json](formula/retuned-tail.json).

## Exact finite supplement

Use the explicit basis

\[
g_k=(X-z)^2(X-w)^2(z-w)^2
\left(X-\frac{z+w}{2}\right)^{N-6-2k}(z-w)^{2k},
\quad0\le k\le\frac{N-6}{2}.
\]

The channel expansion gives every Gram entry of \(\lambda I-T_N\) exactly as

\[
\lambda\langle g_i,g_k\rangle
-2\sum_{j=2}^N\frac{R_j}{\|\phi_{j,N}\|^2}
\langle g_i,\phi_{j,N}\rangle\langle\phi_{j,N},g_k\rangle.
\]

The factor two follows from spectator symmetry and is a quadratic-form identity; it does not require invariance. [finite.py](finite.py) computes these entries with rational arithmetic. Positive LDL pivots certify the bound \(1/3\) at \(N=6,8,10\), and \(3/10\) at \(N=12\). Together with the tail from degree 14, this proves the first two rows of the table. The complete finite data are in [finite-certificate.json](finite-certificate.json).

The stronger targets' degrees below 22 are deliberately left to the separate quartet projection analysis; no bound for them is inferred from the tail.

## Low-degree obstruction

The \(3/10\) assertion cannot be extended to every even mixed-spin degree. At \(N=6\), the space is spanned by

\[
g=(X-z)^2(X-w)^2(z-w)^2.
\]

Its exact norm and compressed Rayleigh quotient are

\[
\|g\|^2=\frac{481}{9900},\qquad
\frac{\langle g,(K_z+K_w)g\rangle}{\|g\|^2}
=\frac{15233}{47619}>\frac3{10}.
\]

This is an obstruction to the blanket mixed-spin estimate, not a counterexample to Virasoro graded positivity. The actual even quartet kernel includes the additional projection associated with the double-pair line.

## Asymptotic consequence

The exact moments give \(C_{22},M_1,M_2=O(N^{-8})\); every fixed low-channel squared overlap tends to zero. For any fixed \(\lambda>5/18\) sufficiently close to \(5/18\), the resolvent criterion's difference therefore tends to

\[
\frac1{5/9-\lambda}-\frac1\lambda>0.
\]

Consequently

\[
\limsup_{N\to\infty,\ N\text{ even}}\|T_N\|_{\mathrm{upper}}\le\frac5{18},
\]

where \(\|T_N\|_{\mathrm{upper}}\) denotes its largest Rayleigh quotient. This is an upper asymptotic statement; no matching lower asymptotic is asserted here.

Reproduce the finite supplement with `uv run --with python-flint python research/virasoro-graded-unitarity/work/q7-even-recoupling/kernel/finite.py`, and the retuned tails with `uv run --with sympy python research/virasoro-graded-unitarity/work/q7-even-recoupling/kernel/formula/derive_targets.py`.
