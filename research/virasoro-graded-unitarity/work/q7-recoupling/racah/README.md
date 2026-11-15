# Uniform odd recoupling bound

**Status: complete all-weight argument with exact finite certificates, not independently reviewed.** On every odd mixed-spin clustered space \(\mathcal U_N\) from [the pair reduction](../../odd-quartic-gap/pair/README.md), the strongest bound established here is

\[
K_z+K_w\preceq\frac5{18}I.
\]

Consequently the quartet pair sum obeys \(A\preceq14I/9\) on the odd \(q=7\) clustered quasiprimary space, giving strict quartic positivity. The sharp proof combines the [resolvent tail](../kernel/sharp.md), valid for every odd \(N\ge29\), with the exact clustered certificates at \(N=7,9,\ldots,27\) given in the final section. Degrees below seven have no mixed-spin clustered polynomial. The intermediate positive-part comparisons below also prove the weaker constants \(2/7\) and \(9/32\), and retain their independent algebraic certificates.

## Racah representation

Let \(U\) exchange the two \(D_2\) spectator factors \(z,w\) in \(D_4(X)\otimes D_2(z)\otimes D_2(w)\). It is a self-adjoint unitary. Couple \((X,z)\) first at relative excitation \(j\), and then couple \(w\) to total excitation \(N\). A concrete orthogonal channel vector is

\[
\phi_{j,N}=(X-z)^j\sum_{k=0}^{N-j}\binom{N-j}{k}(-w)^{N-j-k}
\sum_{a=0}^k\binom ka
\frac{(8+j)_a(4+j)_{k-a}}{(12+2j)_k}X^az^{k-a}.
\]

This follows by applying the pair raising operator to \((X-z)^j\). Write \(d_j=\|\phi_{j,N}\|^2\), \(e_j=\phi_{j,N}/\sqrt{d_j}\), and \(C_{jk}=\langle e_j,Ue_k\rangle\). The diagonal recoupler is

\[
K_ze_j=R_je_j,\qquad R_j=(-1)^j\frac{(4)_j}{(8)_j}.
\]

Every \(g\in\mathcal U_N\) satisfies \(Ug=g\), and its second-order zero at \(X=z\) removes channels zero and one. Discard all negative odd-channel contributions and define the positive finite-rank diagonal operator

\[
D_+=\sum_{2\le j\le N\atop j\text{ even}}R_j|e_j\rangle\langle e_j|.
\]

Then

\[
\langle g,(K_z+K_w)g\rangle
=2\langle g,K_zg\rangle\le2\langle g,D_+g\rangle.
\]

With \(P_+=(I+U)/2\), the nonzero spectrum of \(2P_+D_+P_+\) equals that of

\[
G=D_+^{1/2}(I+U)D_+^{1/2}.
\]

It therefore suffices to prove \(G\preceq\lambda I\) for \(\lambda=2/7\). This relaxation may include vectors outside the clustered space, which only makes the upper bound stronger.

## Scalar tail criterion

Separate channel \(j=2\), where \(r_2=5/18\), from the remaining positive channels. Since \(R_j\le R_4=7/66\) for even \(j\ge4\) and \(I+U\preceq2I\), the remaining block of \(G\) is at most \(7I/33\). Its top diagonal and squared cross-row norm are respectively

\[
a_N=r_2(1+C_{22}),\qquad
\|b_N\|^2=r_2 S_N,\qquad
S_N=\sum_{4\le k<N\atop k\text{ even}}R_kC_{2k}^2.
\]

As \(\lambda>7/33\), the Schur criterion is satisfied whenever

\[
\mathcal D_N(\lambda):=
\bigl(\lambda-r_2(1+C_{22})\bigr)
\left(\lambda-\frac7{33}\right)-r_2S_N>0.
\tag{1}
\]

The strict inequality also implies \(\lambda>a_N\), since \(S_N\ge0\).

## Closed rational row sum

Set \(x=N(N+15)\), \(y=k(k+11)\), and

\[
p(N,k)=36x^2-576x-117xy+91y^2+780y.
\]

Evaluation of the coupled-polynomial overlaps gives

\[
C_{22}=-\frac{119750400(18x^2-1809x+40898)}{(N+2)_{12}},
\tag{2}
\]

\[
R_kC_{2k}^2=
\frac{277200(2k+11)(k+1)_{10}(N+k+12)_3(N-k+1)_3p(N,k)^2}
{(N+1)_{11}(N+4)_{11}N(N-1)(N+2)(N+3)(N+12)(N+13)(N+15)(N+16)}
\tag{3}
\]

for even \(k\). The general finite-sum overlap and norm formulas are implemented in [formula/overlap.py](formula/overlap.py). Equation (3) is especially useful: its denominator is independent of \(k\), and its numerator is a degree-25 polynomial in \(k\).

Put \(N=2m+1\), \(k=2\ell\). Summing (3) over \(\ell=2,\ldots,m\) by the exact Bernoulli-polynomial identity

\[
\sum_{\ell=2}^{m}\ell^a
=\frac{B_{a+1}(m+1)-B_{a+1}(2)}{a+1}
\]

produces a rational function \(S_N\). Substitute this and (2) into (1) with \(\lambda=2/7\). Its denominator is positive for \(m\ge13\). Its degree-24 numerator, after the substitution \(m=u+13\), has all 25 coefficients strictly positive. Therefore \(\mathcal D_N(2/7)>0\) for every real \(m\ge13\), and in particular every odd integer \(N\ge27\).

The exact rational expressions, factored denominator, and all shifted coefficients are retained in [formula/tail-certificate.json](formula/tail-certificate.json). They are generated symbolically by [formula/derive_tail.py](formula/derive_tail.py). This is an algebraic positivity certificate on an infinite interval, not a sampled asymptotic estimate.

## Finite remainder

For \(N=7,9,\ldots,25\), positivity of \(\lambda I-G\) is equivalent by a positive diagonal congruence to positivity of the rational symmetric matrix

\[
M_{jk}=d_j\left(\frac\lambda{R_j}-1\right)\delta_{jk}
-\langle\phi_{j,N},U\phi_{k,N}\rangle,
\qquad j,k\in\{2,4,\ldots,N-1\}.
\]

[finite.py](finite.py) computes these entries directly from the displayed coupled polynomials and the tensor monomial norm \(a!b!c!/[(8)_a(4)_b(4)_c]\). Rational elimination gives strictly positive LDL pivots in every case, of matrix dimensions three through twelve. The pivots are retained in [finite-certificate.json](finite-certificate.json); no floating-point eigenvalues enter the proof. Together with the tail certificate this covers every nonzero \(\mathcal U_N\).

Run the certificates with:

```sh
uv run --with python-flint python research/virasoro-graded-unitarity/work/q7-recoupling/racah/finite.py
uv run --with sympy python research/virasoro-graded-unitarity/work/q7-recoupling/racah/formula/derive_tail.py
```

## Quartic consequence

The exact pair reduction gives \(A\preceq I+2(2/7)I=11I/7\). Hence at \(t=68/7\),

\[
\mathcal R_4\preceq\frac{4287}{490}I,
\qquad
\sum_{i<j}\eta(C_{ij})\preceq\frac{2313}{490}I.
\]

Using \(\gamma=18+10/(t+1)=284/15\), the normalized combined-anchor margin is

\[
6(t-2)\left(t+1-\frac{4287}{490}\right)
-\frac{284}{15}\frac{2313}{490}
=\frac{13656}{8575}>0.
\]

Including the quartic comparison prefactor \(t(t+1)/6\) gives the raw oscillator lower bound \(464304/16807\). Removing the already negative cubic lower layer improves this bound. The result is restricted to odd quasiprimary quartic weights; it does not control even quasiprimaries or higher PBW degree.

## Refined constant

The same symbolic row sum gives a second certificate for \(\lambda=9/32\). After \(N=2m+1\) and \(m=u+17\), all 25 numerator coefficients in (1) are strictly positive. This proves the refined tail for every odd \(N\ge35\); its record is retained alongside the first one in [the tail certificate](formula/tail-certificate.json).

For the finite remainder, use the explicit basis of the actual clustered space

\[
g_k=(X-z)^2(X-w)^2(z-w)^2
\left(X-\frac{z+w}{2}\right)^{N-6-2k}(z-w)^{2k},
\qquad0\le k\le\frac{N-7}{2}.
\]

Expand each vector into the orthogonal channels \(\phi_{j,N}\). On spectator-symmetric vectors, \(\langle g,(K_z+K_w)g\rangle=2\langle g,K_zg\rangle\), so the target matrix entries are exactly

\[
\lambda\langle g_i,g_k\rangle
-2\sum_{j=2}^N\frac{R_j}{d_j}
\langle g_i,\phi_{j,N}\rangle\langle\phi_{j,N},g_k\rangle.
\]

[refined.py](refined.py) verifies strict positive definiteness for every odd \(N=7,9,\ldots,33\) by rational LDL elimination, retaining the negative channels rather than discarding them. The fourteen certificates, with dimensions one through fourteen, are in [refined-certificate.json](refined-certificate.json). Together with the second infinite-tail certificate this proves the claimed \(9/32\) bound at every odd degree.

At \(A\preceq25I/16\), the corresponding pair constants are \(\mathcal R_4\preceq9759I/1120\) and \(\sum\eta\preceq1053I/224\). The \(q=7\) normalized quartic margin is \(3537/980\), and the raw oscillator lower bound is \(300645/4802\).

Reproduce the refined finite certificate with `uv run --with python-flint python research/virasoro-graded-unitarity/work/q7-recoupling/racah/refined.py`.

## Sharp constant

The stronger \(5/18\) estimate retains the negative channels in the symmetry constraint. Put \(\lambda=5/18\). For a target vector \(v\), the conditions \(Uv=v\) and \(v_0=v_1=0\) give

\[
\langle v,(\lambda I-K_z-K_w)v\rangle
=-\lambda|v_2|^2+\sum_{j=3}^N(\lambda-2R_j)|v_j|^2,
\]

\[
(1-C_{22})v_2=\sum_{j=3}^NC_{2j}v_j.
\]

All coefficients in the sum of norms are positive. Weighted Cauchy–Schwarz proves the desired bound whenever

\[
\sum_{j=3}^N\frac{C_{2j}^2}{\lambda-2R_j}
\le\frac{(1-C_{22})^2}{\lambda}.
\tag{4}
\]

The [resolvent calculation](../kernel/sharp.md) treats \(j=3,4,5\) exactly. For \(j\ge6\), use \(\delta=\lambda-2R_6=463/2574\) and

\[
\frac1{\lambda-2R_j}
\le\frac1\lambda+\frac{2R_j}{\lambda^2}
+\frac{4R_j^2}{\lambda^2\delta}.
\]

The exact all-channel moments follow from the arbitrary-\(k\) Racah row in [the formula derivation](formula/README.md). With \(x=N(N+15)\), they are

\[
\sum_{j=0}^NR_jC_{2j}^2
=-\frac{33264000(5x^2-925x+30082)}{(N+2)_{12}},
\]

\[
\sum_{j=0}^NR_j^2C_{2j}^2
=\frac{16800(3543x^2+163350x+1116752)}{(N+2)_{12}}.
\]

After inserting these moments and the low-channel entries, the difference between the right side of (4) and this upper bound for its left side is a rational function. Its denominator is positive in the stated range, and its numerator has strictly positive coefficients after \(N=2m+1\), \(m=u+14\). Hence (4) holds strictly for every odd \(N\ge29\). On this range \(C_{22}<0\), so the symmetry equation's factor \(1-C_{22}\) is nonzero. The exact infinite-interval certificate is [kernel/sharp-tail.json](../kernel/sharp-tail.json), generated by [kernel/derive_sharp.py](../kernel/derive_sharp.py).

For the finite remainder, [sharp.py](sharp.py) applies the clustered Gram construction above with \(\lambda=5/18\) to every odd \(N=7,9,\ldots,27\). Each resulting rational matrix has strictly positive LDL pivots, retained in [sharp-certificate.json](sharp-certificate.json). This supplies all eleven remaining cases without discarding negative channels.

Thus \(K_z+K_w\preceq5I/18\) and \(A\preceq14I/9\) hold at every odd degree. At \(q=7\), the resulting normalized quartic margin is \(19028/3675\), and the raw oscillator lower bound is \(646952/7203\). Removing the negative cubic lower layer improves the bound.

Reproduce the sharp finite certificate with `uv run --with python-flint python research/virasoro-graded-unitarity/work/q7-recoupling/racah/sharp.py`.
