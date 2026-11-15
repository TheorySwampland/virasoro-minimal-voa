# Uniform five eighteenths recoupling bound

**Status: complete all-degree argument, not independently reviewed.** On the odd clustered mixed-spin space \(\mathcal U_N\) defined in [the pair reduction](../../odd-quartic-gap/pair/README.md),

\[
K_z+K_w\prec\frac5{18}I
\]

at every nonzero degree \(N\). In particular the non-strict uniform bound holds across all degrees. The tail proof below covers every odd \(N\ge29\); an exact rational prefix certificate covers odd \(7\le N\le27\). There is no nonzero space below degree seven.

## Channel reduction

Use the orthonormal \((X,z)\) channel basis \(e_j\), \(0\le j\le N\), in \(D_4\otimes D_2\otimes D_2\). Let \(J\) exchange the two \(D_2\) factors and put

\[
R_j=(-1)^j\frac{(4)_j}{(8)_j},\qquad
\lambda=\frac5{18}.
\]

Then \(K_z e_j=R_je_j\), \(K_w=JK_zJ\), and every \(v\in\mathcal U_N\) satisfies \(Jv=v\) and \(v_0=v_1=0\). Therefore

\[
\langle v,(\lambda I-K_z-K_w)v\rangle
=-\lambda|v_2|^2+\sum_{j=3}^N(\lambda-2R_j)|v_j|^2.
\tag{1}
\]

Every coefficient in the sum is positive. The symmetry relation in row two is

\[
(1-J_{22})v_2=\sum_{j=3}^N J_{2j}v_j.
\]

Hence weighted Cauchy–Schwarz proves strict positivity in (1) if

\[
\mathcal L_N:=\sum_{j=3}^N\frac{|J_{2j}|^2}{\lambda-2R_j}
<\frac{(1-J_{22})^2}{\lambda}.
\tag{2}
\]

If \(v_2=0\), positivity already follows directly from (1). This argument uses only one row of \(Jv=v\), so (2) is a sufficient condition on a slightly larger constrained space; it does not assume any unproved characterization of the other rows.

## Exact row and moment

The [Racah formula](../racah/formula/README.md) gives the normalized coefficients. Set

\[
x=N(N+15),\qquad y=j(j+11),
\]

\[
P(x,y)=36x^2-576x-117xy+91y^2+780y,
\]

\[
\mathcal D_N=(N+1)_{11}(N+4)_{11}
N(N-1)(N+2)(N+3)(N+12)(N+13)(N+15)(N+16).
\]

For all \(0\le j\le N\), write \(a_j=|J_{2j}|^2\). Then

\[
a_j=\frac{330(2j+11)(j+1)_{10}(j+4)_4
(N+j+12)_3(N-j+1)_3P(x,y)^2}{\mathcal D_N}.
\tag{3}
\]

The signed diagonal coefficient is

\[
J_{22}=-\frac{119750400(18x^2-1809x+40898)}{(N+2)_{12}}<0
\qquad(N\ge7).
\tag{4}
\]

The sign follows because the quadratic numerator is increasing for \(x\ge154\) and has value \(189200\) at \(x=154\). Thus \(1-J_{22}>1\), and the exceptional zero case does not arise.

Orthogonality gives \(\sum a_j=1\). Two further exact row moments are

\[
M_1:=\sum_{j=0}^N R_ja_j
=-\frac{33264000(5x^2-925x+30082)}{(N+2)_{12}},
\tag{5}
\]

\[
M_2:=\sum_{j=0}^N R_j^2a_j
=\frac{16800(3543x^2+163350x+1116752)}{(N+2)_{12}}.
\tag{6}
\]

These formulas involve signed \(R_j\) in the first moment; replacing it by its absolute value would lose the bound. They follow by substituting (3): \(R_ja_j\) is \((-1)^j\) times a polynomial in \(j\), divided by \(\mathcal D_N\), while \(R_j^2a_j\) is polynomial because \((j+4)_4\) divides \((j+1)_{10}\). For odd \(N\), the required finite sums are the exact identities

\[
\sum_{j=0}^N(-1)^jj^r=\frac{E_r(0)-E_r(N+1)}2,
\qquad
\sum_{j=0}^Nj^r=\frac{B_{r+1}(N+1)-B_{r+1}(0)}{r+1},
\]

with Euler and Bernoulli polynomials. The derivation is implemented symbolically in [derive_sharp.py](derive_sharp.py).

## Uniform tail estimate

Keep the channels \(j=3,4,5\) exactly. For every \(j\ge6\),

\[
\lambda-2R_j\ge\delta:=\lambda-2R_6=\frac{463}{2574}>0.
\]

The exact resolvent identity gives

\[
\frac1{\lambda-2R_j}
=\frac1\lambda+\frac{2R_j}{\lambda^2}
+\frac{4R_j^2}{\lambda^2(\lambda-2R_j)}
\le\frac1\lambda+\frac{2R_j}{\lambda^2}
+\frac{4R_j^2}{\lambda^2\delta}.
\]

Define

\[
T_0=1-\sum_{j=0}^5a_j,\qquad
T_1=M_1-\sum_{j=0}^5R_ja_j,\qquad
T_2=M_2-\sum_{j=0}^5R_j^2a_j.
\]

It follows that

\[
\mathcal L_N\le
\sum_{j=3}^5\frac{a_j}{\lambda-2R_j}
+\frac{T_0}{\lambda}+\frac{2T_1}{\lambda^2}
+\frac{4T_2}{\lambda^2\delta}=:\mathcal B_N.
\tag{7}
\]

Substituting (3)–(6) into

\[
\mathcal E_N=\frac{(1-J_{22})^2}{\lambda}-\mathcal B_N
\]

produces an explicit rational function. After \(N=2m+1\), its denominator is

\[
38429\,m(m+1)(m+2)^2(m+3)^2(m+4)^2(m+5)^2(m+6)^2(m+7)^2(m+8)
(2m+1)(2m+3)^2(2m+5)^2(2m+7)^2(2m+9)^2(2m+11)^2(2m+13)^2(2m+15)(2m+17),
\]

which is positive for \(m\ge3\). Its degree-22 numerator, after the shift \(m=u+14\), has all 23 coefficients strictly positive. The exact numerator, factored denominator, and complete coefficient list are stored in [sharp-tail.json](sharp-tail.json). This is a polynomial positivity certificate for every real \(u\ge0\), hence for every odd \(N\ge29\). It proves \(\mathcal E_N>0\), and (7) proves (2) throughout that range.

## Finite prefix and consequence

For odd \(N=7,9,\ldots,27\), [the exact prefix script](../racah/sharp.py) forms the matrix of \(\lambda I-K_z-K_w\) on an explicit basis of the actual hard-core space and uses rational \(LDL^T\) elimination. Every pivot is positive; [sharp-certificate.json](../racah/sharp-certificate.json) records the complete result. The prefix has eleven finite blocks and complements the uniform tail proof; no positivity inference is made beyond the computed range without the tail certificate.

Together these arguments prove the stated inequality at every nonzero odd degree. Via \(6RR^*=I+2K_z+2K_w\), the four-particle pair sum obeys \(\sum P_{ij}\prec14I/9\) on each odd clustered block. The previously derived quartic comparison consequently has the strictly positive \(q=7\) margin \(19028/3675\).

Reproduce the tail certificate with `uv run --with sympy python research/virasoro-graded-unitarity/work/q7-recoupling/kernel/derive_sharp.py`; reproduce the finite prefix with the command documented in its script.
