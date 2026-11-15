# Exact endpoint prefix

The endpoint contribution in the \(q=7\) mixed functional has normalized squared norm less than \(26000\) at each even weight \(30\le h\le66\). This follows from nineteen exact rational inequalities for a scalar polynomial kernel. No new Virasoro Gram matrix or quasiprimary projection matrix is needed. Together with the [analytic endpoint tail](endpoint-tail.md), it covers every even weight \(h\ge30\). The result awaits independent review.

## Centered functional

Set \(N=h-8\) and

\[
w(t,s)=\operatorname{per}_4[G(t_i,t_j)]
=16t(1-t)s(1-s)+4G(t,s)^2,
\qquad G(t,s)=\min(t,s)(1-\max(t,s)).
\]

The scalar endpoint functional is

\[
J_4(F)=\int_0^1\!\int_0^1w(t,s)F(0,1,t,s)\,dt\,ds.
\]

A quasiprimary homogeneous polynomial is translation invariant, so

\[
F(0,1,t,s)=F(-1/2,1/2,t-1/2,s-1/2).
\tag{1}
\]

Define the right side of (1) as a functional on the entire homogeneous degree-\(N\) space in four labeled \(D_2\) variables. Its restriction to the symmetric quasiprimary space is the required functional; its full norm is therefore an upper bound. Centering is performed in the evaluation arguments, without assuming that translation acts unitarily on the full homogeneous space.

The product norm is \(\|z^k\|^2=\prod_i k_i!/(4)_{k_i}\). Put

\[
m_{r,s}=\int_0^1\!\int_0^1w(t,u)(2t-1)^r(2u-1)^s\,dt\,du.
\]

Orthogonality of monomials and Vandermonde convolution give the exact full-space norm

\[
\boxed{\quad
\mathcal J_N^2
=4^{-N}\sum_{r+s\le N}
\binom{r+3}{3}\binom{s+3}{3}
\binom{N-r-s+7}{7}\,m_{r,s}^2.
\quad}
\tag{2}
\]

Indeed a monomial with the last two exponents \(r,s\) has functional value \((-1)^{k_1}2^{-N}m_{r,s}\). Summing its squared value divided by its norm over \(k_1+k_2=N-r-s\) yields the last binomial coefficient in (2). Every term in (2) is nonnegative.

## Exact moments

Define

\[
A_r=\int_0^1t(1-t)(2t-1)^r\,dt
=\begin{cases}\dfrac1{2(r+1)(r+3)},&r\text{ even},\\0,&r\text{ odd},\end{cases}
\]

and let \(L_j=2/(j+1)\) for even \(j\), and zero for odd \(j\). Splitting the Green kernel at \(t=u\), then substituting \(x=2t-1,y=2u-1\), gives

\[
m_{r,s}=16A_rA_s+\frac{I_{r,s}+I_{s,r}}{16},
\tag{3}
\]

\[
I_{r,s}=\sum_{a,b=0}^2
\frac{\binom2a\binom2b(-1)^b}{r+a+1}
\left[L_{r+s+a+b+1}-(-1)^{r+a+1}L_{s+b}\right].
\tag{4}
\]

To see (4), integrate

\[
I_{r,s}=\int_{-1}^1y^s(1-y)^2
\left(\int_{-1}^y x^r(1+x)^2\,dx\right)dy.
\]

All moments are rational, with nine summands in (4). In particular \(m_{0,0}=22/45\).

## Line normalization and certificate

The [exact mixed-functional identity](double-pair/mixed-functional.md) gives endpoint coefficient

\[
27\sqrt6\,b,\qquad
b=24cA_c^2=-\frac{1568352}{8575}.
\]

The canonical line has squared oscillator norm \(\tau_hG_h\), where

\[
G_h=2\frac{\Gamma(h)^2}{\Gamma(2h-1)}P_G(h(h-1)),
\qquad \tau_h>\frac{999}{1000}
\quad(h\ge30).
\]

Here \(P_G\) is the exact polynomial from the [double-pair line](double-pair/README.md). It follows that the normalized squared endpoint-functional norm is bounded above by

\[
B_h=\frac{4374(1568352/8575)^2\mathcal J_{h-8}^2}
{2(999/1000)\,[\Gamma(h)^2/\Gamma(2h-1)]P_G(h(h-1))}.
\tag{5}
\]

[endpoint-prefix.py](endpoint-prefix.py) evaluates (2)–(5) with rational arithmetic at exactly the nineteen required even weights. The [saved certificate](endpoint-prefix.json) proves \(B_h<26000\) at every one of them. Its largest bound occurs at weight 30 and is approximately \(25305.581\); the certificate retains the exact fraction. No monotonicity is inferred from these finite values. The separate analytic tail covers every even weight at least 68.
