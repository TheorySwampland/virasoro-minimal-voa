# Even recoupling tail

**Status: exact uniform tail bound, not independently reviewed.** The quadratic-form compression of \(K_z+K_w\) to the total-degree-\(N\) subspace satisfying \(Uv=v\) and \(v_0=v_1=0\) obeys the following strict bounds:

| Target | Uniform even-degree range |
| --- | --- |
| \(3/10\) | \(N\ge14\) |
| \(9/32\) | \(N\ge22\) |
| \(253/900=5/18+1/300\) | \(N\ge22\) |

Here \(U\) exchanges the two \(D_2\) factors in \(D_4\otimes D_2\otimes D_2\). These bounds apply in particular to the even mixed-spin hard-core subspace. No invariance of that subspace under \(K_z+K_w\) is assumed or asserted. This note supplies the infinite tail; it makes no claim about the finite prefix or the complete even-weight VOA problem.

## Channel criterion

Use the coupled orthonormal basis from [the Racah derivation](../../../q7-recoupling/racah/formula/README.md), and put

\[
R_j=(-1)^j\frac{(4)_j}{(8)_j},\qquad
\lambda=\frac3{10},\qquad d=2R_2-\lambda=\frac{23}{90}.
\]

Write \(C_{jk}=\langle e_j,Ue_k\rangle\). Since \(Uv=v\),

\[
\langle v,(\lambda I-K_z-K_w)v\rangle
=-d|v_2|^2+\sum_{j=3}^N(\lambda-2R_j)|v_j|^2.
\]

Every coefficient in the sum is positive. The second row of \(Uv=v\) gives

\[
(1-C_{22})v_2=\sum_{j=3}^NC_{2j}v_j.
\]

Weighted Cauchy–Schwarz therefore proves the target strict positivity if

\[
\mathcal L_N:=\sum_{j=3}^N\frac{C_{2j}^2}{\lambda-2R_j}
<\frac{(1-C_{22})^2}{d}.
\tag{1}
\]

The case \(v_2=0\) follows directly from the positive coefficients. Condition (1) also ensures \(1-C_{22}\ne0\).

## Exact even moment

Set

\[
x=N(N+15),\qquad y=j(j+11),\qquad
P=36x^2-576x-117xy+91y^2+780y,
\]

\[
D_N=(N+1)_{11}(N+4)_{11}
N(N-1)(N+2)(N+3)(N+12)(N+13)(N+15)(N+16).
\]

The parity-independent squared row formula is

\[
a_j:=C_{2j}^2=
\frac{330(2j+11)(j+1)_{10}(j+4)_4
(N+j+12)_3(N-j+1)_3P^2}{D_N}.
\]

For even \(N\), the signed diagonal and first signed moment have positive prefactors:

\[
C_{22}=\frac{119750400(18x^2-1809x+40898)}{(N+2)_{12}},
\]

\[
M_1:=\sum_{j=0}^NR_ja_j
=\frac{33264000(5x^2-925x+30082)}{(N+2)_{12}}.
\]

The second moment is

\[
M_2:=\sum_{j=0}^NR_j^2a_j
=\frac{16800(3543x^2+163350x+1116752)}{(N+2)_{12}}.
\]

Orthogonality gives \(\sum a_j=1\). These moment formulas follow directly from the squared row: the first summand is \((-1)^j\) times a polynomial in \(j\), and the second is polynomial. For even \(N\), the required exact sums are

\[
\sum_{j=0}^N(-1)^jj^r=\frac{E_r(0)+E_r(N+1)}2,
\qquad
\sum_{j=0}^Nj^r=\frac{B_{r+1}(N+1)-B_{r+1}(0)}{r+1}.
\]

Thus the first formula uses the plus sign in the Euler-polynomial identity. The derivation does not infer the even result from an odd-degree numerical calculation.

## Resolvent estimate

Retain \(j=3,4,5\) exactly. For every \(j\ge6\),

\[
\lambda-2R_j\ge\delta_6:=\lambda-2R_6=\frac{289}{1430}>0.
\]

The identity

\[
\frac1{\lambda-2R_j}
=\frac1\lambda+\frac{2R_j}{\lambda^2}
+\frac{4R_j^2}{\lambda^2(\lambda-2R_j)}
\]

gives an upper bound after replacing its last denominator by \(\delta_6\). Define

\[
T_0=1-\sum_{j=0}^5a_j,\quad
T_1=M_1-\sum_{j=0}^5R_ja_j,\quad
T_2=M_2-\sum_{j=0}^5R_j^2a_j.
\]

Then

\[
\mathcal L_N\le\mathcal B_N:=
\sum_{j=3}^5\frac{a_j}{\lambda-2R_j}
+\frac{T_0}{\lambda}+\frac{2T_1}{\lambda^2}
+\frac{4T_2}{\lambda^2\delta_6}.
\]

The signed first moment is retained; replacing it by an absolute-value estimate is unnecessary.

## Infinite-interval certificate

Substitute the exact row and moments into

\[
\mathcal E_N=\frac{(1-C_{22})^2}{d}-\mathcal B_N.
\]

After \(N=2m\), the denominator factors as

\[
\begin{aligned}
10987491\,&m(m+1)^2(m+2)^2(m+3)^2(m+4)^2(m+5)^2(m+6)^2(m+7)(m+8)\\
&\cdot(2m-1)(2m+1)(2m+3)^2(2m+5)^2(2m+7)^2
(2m+9)^2(2m+11)^2(2m+13)^2(2m+15),
\end{aligned}
\]

which is positive for \(m\ge3\). Its degree-30 numerator becomes a polynomial with 31 strictly positive coefficients under \(m=u+7\). Hence \(\mathcal E_N>0\) for every real \(u\ge0\), proving (1) for all even \(N\ge14\).

The full numerator, denominator, moments, and shifted coefficient list are saved in [tail-certificate.json](tail-certificate.json). The exact symbolic construction and coefficient check are in [derive_tail.py](derive_tail.py). Reproduce them with

```sh
uv run --with sympy python research/virasoro-graded-unitarity/work/q7-even-recoupling/kernel/formula/derive_tail.py
```

## Stronger target

The same exact row and moments can be used without alteration for any target \(\lambda\) with \(2R_4<\lambda<2R_2\). Replace the adverse coefficient by \(d=5/9-\lambda\), and the uniform resolvent denominator by \(\delta_6=\lambda-14/143\). The sufficient inequality remains

\[
\frac{(1-C_{22})^2}{d}
-\sum_{j=3}^5\frac{a_j}{\lambda-2R_j}
-\frac{T_0}{\lambda}-\frac{2T_1}{\lambda^2}
-\frac{4T_2}{\lambda^2\delta_6}>0.
\]

For \(\lambda=9/32\) and \(\lambda=253/900\), writing \(N=2m\) again produces degree-30 numerators and positive factored denominators. In both cases, all 31 numerator coefficients become strictly positive after \(m=u+11\). This proves both stronger bounds for every even \(N\ge22\).

All three target records, including the unchanged \(3/10\) result, are saved in [retuned-tail.json](retuned-tail.json). The retuning uses the already derived moments and is reproduced by

```sh
uv run --with sympy python research/virasoro-graded-unitarity/work/q7-even-recoupling/kernel/formula/derive_targets.py
```

The actual even hard-core space begins at degree six. Thus the \(3/10\) tail leaves only \(N=6,8,10,12\), while either stronger target leaves \(N=6,8,\ldots,20\), to a separate finite-prefix argument.
