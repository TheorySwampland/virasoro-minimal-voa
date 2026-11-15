# Bessel formula for the cycle constant

Status: the Fredholm identity, positive recurrence, sharp uniform coefficient bound, and first-zero asymptotic below hold for every degree. The Fredholm identity and the rational bounds are derived directly. Standard Bessel notation and product conventions agree with [DLMF §10.21](https://dlmf.nist.gov/10.21), but no numerical zero table is needed for the proofs.

## Definition and determinant

On \(L^2(\mathbb R_+,dt)\), define

\[
(Kf)(t)=\int_0^\infty e^{-\max(t,s)}f(s)\,ds.
\]

For \(p\ge0\), let

\[
d_p=\int_{\mathbb R_+^p}
\operatorname{per}_2[e^{-\max(t_i,t_j)}],dt_1\cdots dt_p,
\qquad d_0=1,
\]

where the weight of a permutation is \(2^{\#\mathrm{cycles}}\). Put \(a_p=d_p/p!\).

The operator is positive and trace class. Indeed define

\[
(Af)(u)=\int_0^u f(t)\,dt,
\qquad A:L^2(dt)\longrightarrow L^2(e^{-u}du).
\]

Then \(K=A^*A\) and

\[
\|A\|_{\mathrm{HS}}^2=\int_0^\infty ue^{-u}du=1,
\qquad \operatorname{Tr}K=1.
\]

In particular its eigenvalues \(\lambda_j\) are positive and summable. The integral defining \(d_p\) is finite: positive semidefiniteness gives \(K_{ij}\le\sqrt{K_{ii}K_{jj}}\), and therefore

\[
\operatorname{per}_2[K_{ij}]
\le (2)_p\prod_iK_{ii}=(p+1)!e^{-\sum_i t_i}.
\]

Make the unitary change of measure \(x=e^{-t}\). The kernel becomes \(\min(x,y)\) on \(L^2((0,1),dx/x)\). At ordered points \(0<x_1<\cdots<x_p<1\), elementary row differences give

\[
\det[\min(x_i,x_j)]
=x_1(x_2-x_1)\cdots(x_p-x_{p-1}).
\]

Let \(I_p(y)\) denote the integral of this determinant over \(0<x_1<\cdots<x_p<y\), with measure \(\prod_i dx_i/x_i\), and put \(I_0(y)=1\). Writing the last gap as an integral and interchanging integrations gives

\[
I_p(y)=\int_0^y\frac{ds}{s}\int_0^s I_{p-1}(r)\,dr.
\]

Induction now gives \(I_p(y)=y^p/(p!)^2\). Thus the Fredholm series is exactly

\[
\boxed{\qquad
D(z):=\det(I-zK)
=\sum_{p\ge0}\frac{(-z)^p}{(p!)^2}
=J_0(2\sqrt z).
\qquad}
\tag{1}
\]

The last expression is an entire function of \(z\); the square root is only notation for its even Bessel series.

The cycle expansion of the Fredholm determinant gives

\[
\exp\left(2\sum_{k\ge1}\frac{z^k}{k}\operatorname{Tr}K^k\right)
=\sum_{p\ge0}\frac{d_p}{p!}z^p.
\]

This follows directly from the labeled-permutation cycle formula: a cycle of length \(k\) integrates to \(\operatorname{Tr}K^k\), with cycle weight two. Consequently

\[
\boxed{\qquad
\sum_{p\ge0}a_pz^p=J_0(2\sqrt z)^{-2},
\qquad d_p=p![z^p]J_0(2\sqrt z)^{-2}.
\qquad}
\tag{2}
\]

## Positive exact recurrence

Set \(s_n=\operatorname{Tr}K^n\) and

\[
r(z)=-z\frac{D'(z)}{D(z)}=\sum_{n\ge1}s_nz^n.
\]

The power series in (1) obeys \(zD''+D'+D=0\), which gives \(zr'=z+r^2\). Hence

\[
s_1=1,\qquad
s_n=\frac1n\sum_{j=1}^{n-1}s_js_{n-j}\quad(n\ge2).
\tag{3}
\]

Logarithmic differentiation of (2) then gives

\[
a_0=1,\qquad
a_n=\frac2n\sum_{k=1}^n s_ka_{n-k}\quad(n\ge1).
\tag{4}
\]

These recurrences use only positive rational numbers, so they avoid cancellation from reciprocal-series inversion. Equivalently,

\[
d_n=2\sum_{k=1}^n\frac{(n-1)!}{(n-k)!}\,s_kd_{n-k}.
\]

For a one-sequence alternative, Vandermonde summation gives

\[
D(z)^2=\sum_{k\ge0}(-1)^k\frac{\binom{2k}{k}}{(k!)^2}z^k,
\]

so

\[
a_n=\sum_{k=1}^n(-1)^{k+1}
\frac{\binom{2k}{k}}{(k!)^2}a_{n-k}.
\]

The positive version (3)–(4) is preferable for exact computation. The generic [cycle.py](cycle.py) implements it; it does not use a Virasoro Gram matrix or a finite-weight positivity test.

## Sharp uniform bound

The coefficient sequence \((a_n)\) is log-concave:

\[
a_n^2\ge a_{n-1}a_{n+1}.
\tag{5}
\]

To prove this, use the trace-class product

\[
D(z)^{-2}=\prod_j(1-\lambda_jz)^{-2}.
\]

Each factor has coefficients \((n+1)\lambda_j^n\), a log-concave sequence without internal zeros. Convolution preserves this property. One elementary proof is to form the lower-triangular Toeplitz matrix of each sequence: log-concavity without gaps is equivalent to nonnegativity of every two-by-two minor, convolution corresponds to matrix multiplication, and Cauchy–Binet preserves those minors. Finite products therefore have log-concave coefficients. Their coefficients converge under the trace-class limit, proving (5).

The ratios \(a_{n+1}/a_n\) are consequently nonincreasing. Recurrences (3)–(4) give the neighboring ratios

\[
\frac{a_3}{a_2}=\frac{46}{45}>1,
\qquad
\frac{a_4}{a_3}=\frac{677}{736}<1,
\qquad a_3=\frac{23}{9}.
\]

They locate the global maximum, with no further degree checks:

\[
\boxed{\qquad
0<a_p\le\frac{23}{9},\qquad
d_p\le\frac{23}{9}\,p!\quad(p\ge0).
\qquad}
\tag{6}
\]

The constant is sharp, since equality holds at \(p=3\).

## First zero and exponential scale

The eigenvalue equation gives a second direct identification of the spectral parameter. If \(g=Kf\) in the \(x\)-coordinate, then

\[
g''(x)=-\frac{f(x)}x,\qquad g(0)=0,\quad g'(1)=0.
\]

For an eigenvalue \(\lambda>0\), the regular solution is proportional to

\[
f(x)=\sqrt x\,J_1\!\left(2\sqrt{x/\lambda}\right).
\]

Its derivative at one vanishes exactly when \(J_0(2/\sqrt\lambda)=0\). Thus

\[
\lambda_j=\frac4{j_{0,j}^2},\qquad
\rho_j=\lambda_j^{-1}=\frac{j_{0,j}^2}{4}.
\]

The zero is simple because a simultaneous zero of \(D,D'\) at a positive point would contradict uniqueness for \(zD''+D'+D=0\). Positivity of \(K\) puts all Fredholm zeros on the positive real axis. The first one is \(\rho=\rho_1\). This agrees with the classical Bessel product [DLMF 10.21.15](https://dlmf.nist.gov/10.21.E15).

Define

\[
A=-\rho D'(\rho)=\sqrt\rho\,J_1(j_{0,1})>0.
\]

If \(w=1-z/\rho\), the differential equation evaluated at \(\rho\) gives \(D''(\rho)=-D'(\rho)/\rho\), hence

\[
D(z)=Aw\left(1+\frac w2+O(w^2)\right),
\]

\[
D(z)^{-2}=A^{-2}(w^{-2}-w^{-1})+\text{a function analytic at }\rho.
\]

After removing these two principal terms, the remainder is analytic in \(|z|<\rho_2\). Therefore, for any fixed \(R\) with \(\rho<R<\rho_2\),

\[
\boxed{\qquad
a_p=\frac{p}{\rho J_1(j_{0,1})^2}\,\rho^{-p}+O(R^{-p}),
\qquad
d_p\sim\frac{p\,p!}{\rho J_1(j_{0,1})^2}\,\rho^{-p}.
\qquad}
\tag{7}
\]

The exact leading polynomial is \(p\), rather than \(p+1\); its constant term cancels because of the Bessel equation.

## Uniform exponential bound

Write \(D(z)=(1-z/\rho)E(z)\). The coefficients \(b_k\) of

\[
E(z)^{-2}=\prod_{j\ge2}(1-z/\rho_j)^{-2}=\sum_{k\ge0}b_kz^k
\]

are nonnegative. At \(z=\rho\), the previous expansion gives

\[
\sum_kb_k\rho^k=A^{-2},\qquad
\sum_kkb_k\rho^k=A^{-2}.
\]

Convolving with \((1-z/\rho)^{-2}\) now yields the all-degree bounds

\[
A^{-2}p\,\rho^{-p}\le a_p
\le A^{-2}(p+1)\rho^{-p}.
\tag{8}
\]

For the lower bound, extend the finite convolution sum to infinity: the missing terms have coefficients \(p-k+1\le0\), so extension can only lower the sum.

A completely rational version follows from the alternating series in (1). The fifth partial sum at \(36/25\) is

\[
\sum_{k=0}^{5}\frac{(-36/25)^k}{(k!)^2}
=\frac{608149}{244140625}>0,
\]

while the sixth partial sum at \(29/20\) is

\[
\sum_{k=0}^{6}\frac{(-29/20)^k}{(k!)^2}
=-\frac{60108843959}{33177600000000}<0.
\]

The tails alternate with decreasing magnitude. Also \(-D'(z)\ge1-z/2>0\) for \(0\le z\le29/20\), so these signs isolate the first zero:

\[
\frac{36}{25}<\rho<\frac{29}{20}.
\]

Writing \(q(z)=-D'(z)\), its alternating series gives

\[
q(z)\ge1-\frac z2+\frac{z^2}{12}-\frac{z^3}{144}.
\]

The cubic on the right is decreasing on this interval. Hence

\[
A=\rho q(\rho)
>\frac{36}{25}\left(1-\frac{29}{40}
+\frac{(29/20)^2}{12}-\frac{(29/20)^3}{144}\right)
=\frac{494251}{800000}>\frac35.
\]

Combining with (8) gives an explicit exponential estimate independent of special-function constants:

\[
\boxed{\qquad
d_p<\frac{25}{9}(p+1)p!\left(\frac{25}{36}\right)^p.
\qquad}
\tag{9}
\]

The sharp uniform bound (6) is stronger at small degree; (9) displays exponential decay of \(d_p/p!\), while (7) gives its exact exponential rate.
