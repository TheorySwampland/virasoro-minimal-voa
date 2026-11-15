# Jacobi realization and boundary-term bound

Status: the quasiprimary norm has an exact Dirichlet–Jacobi realization. For the identity-permutation contribution to the quartic Volterra density, this gives a uniform raw two-fermion bound below \(9.838\) at every even weight \(h\ge20\). The bound concerns that contribution alone; it does not prove the required bound for the complete density or for the quadratic-adjusted functional. The parent Volterra-bound calculation treats the other cycle contributions.

## Exact quasiprimary norm

Let \(f(z)=\sum_{|k|=N}c_kz^k\) be homogeneous in four variables, with product \(D_2\) norm

\[
\|f\|^2=\sum_{|k|=N}|c_k|^2\prod_{i=1}^4\frac{k_i!}{(4)_{k_i}}.
\]

Define the divided-Pochhammer transform

\[
\psi(x)=\mathcal Bf(x)
=\sum_{|k|=N}\frac{c_kx^k}{\prod_i(4)_{k_i}}.
\tag{1}
\]

The translation condition is exactly

\[
\sum_i\partial_{z_i}f=0
\quad\Longleftrightarrow\quad
\sum_i(x_i\partial_{x_i}^2+4\partial_{x_i})\psi=0.
\tag{2}
\]

For example, \((x\partial_x^2+4\partial_x)x^k/(4)_k=kx^{k-1}/(4)_{k-1}\), which proves the intertwining coefficient by coefficient.

Let \(U\) have the probability distribution \(\operatorname{Dirichlet}(4,4,4,4)\). On the space satisfying (2), the exact norm identity is

\[
\boxed{\qquad
\|f\|^2=(16)_{2N}\,\mathbb E|\psi(U)|^2.
\qquad}
\tag{3}
\]

Here is a direct proof fixing the normalization. Take four independent Gaussian blocks \(Y_i\in\mathbb R^8\), each with density \(\pi^{-4}e^{-|Y_i|^2}\), and put \(X_i=|Y_i|^2\). Then the \(X_i\) are independent gamma variables of shape four. The polynomial \(\psi(|Y_1|^2,\ldots,|Y_4|^2)\) has Euclidean degree \(2N\), and (2) makes it harmonic because the Euclidean Laplacian is four times the operator in (2). For harmonic polynomials of degree \(2N\), Gaussian integration is \(2^{-2N}\) times the Euclidean Fischer form. The radial monomials have Fischer norms \(4^Nk!\prod_i(4)_{k_i}\), with distinct multi-indices orthogonal. The factors of four cancel, giving precisely the norm on the left of (3). Finally \(S=\sum_iX_i\) is gamma of shape sixteen, independent of \(U_i=X_i/S\), and homogeneity gives \(\mathbb E S^{2N}=(16)_{2N}\).

The restrictions \(\psi|_{\sum x_i=1}\) are exactly the orthogonal Dirichlet–Jacobi polynomials of total degree \(N\). Orthogonality to every lower degree follows from orthogonality of Euclidean spherical harmonics; dimensions agree. Thus (3) preserves the quasiprimary projection before any absolute-value estimate.

## Hard-core constraint after transformation

The condition \(\Delta^2\mid f\) does not become ordinary divisibility of \(\psi\). It instead has a useful exact conditional-expectation description. For each pair \(i,j\), let \(C_{ij}\) average over the ratio \(U_i/(U_i+U_j)\), keeping the sum and the other coordinates fixed. That ratio has the beta distribution \(\operatorname{Beta}(4,4)\). Then

\[
C_{ij}\psi=0\quad\Longleftrightarrow\quad
f\big|_{z_i=z_j}=0.
\tag{4}
\]

Indeed conditional integration replaces

\[
\frac{x_i^ax_j^b}{(4)_a(4)_b}
\quad\text{by}\quad
\frac{(x_i+x_j)^{a+b}}{(8)_{a+b}},
\]

which is the divided-Pochhammer transform of the diagonal restriction. For symmetric \(f\), vanishing on every diagonal is equivalent to divisibility by \(\Delta^2\). Consequently the transformed hard-core space is the intersection of the kernels of six explicit beta conditional expectations, inside the Jacobi degree-\(N\) space. These are orthogonal projections in Dirichlet \(L^2\). This supplies a precise recoupling constraint that remains available beyond the full-space bound below.

## Boundary density

Write

\[
H(p)=\prod_{i=1}^4p_i^{-2},\qquad
Z=\mathbb E_{\mathrm{Dir}(4)}H=200200.
\]

The normalized density \(H/Z\) changes \(\operatorname{Dir}(4,4,4,4)\) to \(\operatorname{Dir}(2,2,2,2)\). Let \(\Pi_N\) be the orthogonal degree-\(N\) Dirichlet–Jacobi projection, interpreted by its finite polynomial moments, and put

\[
a_N=\|\Pi_N(H/Z)\|^2\ge0.
\tag{5}
\]

Although \(H\notin L^2(\mathrm{Dir}(4))\), these finite projections are well defined because all polynomial moments are finite.

The identity permutation in \(\operatorname{per}_2[\min(r_i,r_j)]\) contributes exactly \(16\prod_ir_i\). Its Laplace transform is \(16H(p)\), so the singularity is present in the exact density, not merely in an upper envelope. Using the parent [normalized functional](../../../fermion-anchor/volterra/README.md), its raw negative relative magnitude on the full quasiprimary space is

\[
\zeta_h^{\mathrm{id}}
=\frac{4374(16Z)^2}{15!(h-1)h(2h-1)}a_{h-8}.
\tag{6}
\]

Restriction to the hard-core subspace can only reduce this norm.

## Positive Jacobi kernel identity

Use the degree kernels of [Griffiths–Spanò, Proposition 2.1, Eqs. (2.19)–(2.23)](https://wrap.warwick.ac.uk/id/eprint/35071/1/WRAP_Griffiths_10-07w.pdf), also available in [arXiv:1003.5131](https://arxiv.org/abs/1003.5131). For the present parameters define

\[
\xi_m(x,y)=(16)_m\sum_{|k|=m}\frac{m!}{k!}
\prod_i\frac{(x_iy_i)^{k_i}}{(4)_{k_i}}.
\]

For independent \(X,Y\sim\operatorname{Dir}(2,2,2,2)\), their expectation satisfies the positive triangular relation

\[
M_m:=\mathbb E\xi_m(X,Y)
=1+\sum_{n=1}^m\frac{m!}{(m-n)!(16+m)_n}a_n.
\tag{7}
\]

Direct Dirichlet moments give

\[
M_m=\frac{(16)_m m!}{(8)_m^2}[z^m]J(z)^4,
\qquad
J(z)={}_2F_1(2,2;4;z)
=\sum_{k\ge0}\frac{6(k+1)}{(k+2)(k+3)}z^k.
\]

Multiplying (7) by \((8)_m^2z^m/[(16)_m m!]\), summing, and putting \(a_0=1\) yields

\[
J(z)^4=\sum_{n\ge0}a_n\frac{(8)_n^2}{(16)_{2n}}
z^n{}_2F_1(n+8,n+8;2n+16;z).
\tag{8}
\]

All coefficients \(a_n\) are nonnegative because they are squared projection norms. This sign information is retained in the next change of variable.

## Quadratic transform

Set \(z=4\rho/(1+\rho)^2\), \(q=\rho^2\), and

\[
L(q)={}_2F_1(1/2,2;5/2;q)
=\sum_{k\ge0}\ell_kq^k,
\qquad \ell_k=\frac{3(k+1)}{(2k+1)(2k+3)}.
\]

The standard quadratic hypergeometric transformation, or direct comparison of its differential equation and value at zero, turns (8) into

\[
L(q)^4=
\sum_{m\ge0}a_{2m}d_mq^m
{}_2F_1(1/2,2m+8;2m+17/2;q),
\qquad d_m=\frac{(8)_{2m}}{(17/2)_{2m}}.
\tag{9}
\]

The odd coefficients vanish: before writing (9), the transformed left side is even in \(\rho\), whereas the right side has nonnegative coefficients. If

\[
c_m=[q^m]L(q)^4,
\]

positivity of every hypergeometric coefficient in (9) gives

\[
\boxed{\qquad a_{2m}\le\frac{c_m}{d_m}.\qquad}
\tag{10}
\]

This estimate is substantially sharper than taking absolute values in the original interval integral.

## Uniform bound

The explicit \(\ell_k\) satisfy

\[
\frac{(k+1)\ell_{k+1}-k\ell_k}{\ell_k}
=\frac2{2k+5}\le\frac25.
\]

Hence \((1-q)L'\le(2/5)L\) coefficientwise. Multiplication by \(4L^3\), whose coefficients are positive, gives

\[
(m+1)c_{m+1}\le(m+8/5)c_m.
\tag{11}
\]

Combining (6), (10), and (11), the resulting upper bound is proportional to

\[
R_m=\frac{c_m}{d_m(2m+7)(2m+8)(4m+15)}.
\]

Its consecutive ratio is bounded by

\[
\frac{R_{m+1}}{R_m}
\le\frac{(5m+8)(4m+17)(2m+7)(4m+15)}
{4(5m+5)(2m+9)^2(2m+10)}<1.
\]

The denominator minus numerator is exactly

\[
304m^3+2706m^2+6467m+1920>0.
\]

Thus the bound decreases for every \(m\ge0\). The required range \(h\ge20\), even, is \(m\ge6\). The initial values are obtained from a fixed finite coefficient:

\[
c_6=\frac{7417404}{2786875},\qquad
d_6=\frac{16777216}{26776715}.
\]

Substitution gives the uniform theorem

\[
\boxed{\qquad
\zeta_h^{\mathrm{id}}
\le\frac{15605363160189}{1586364416000}
=9.83718684231316\ldots<10.25,
\quad h\ge20\text{ even}.
\qquad}
\tag{12}
\]

This uses one exact coefficient at \(m=6\) and an all-\(m\) monotonicity inequality, rather than a weight scan.

## Exact coefficient check

For reproducibility, inversion of (7) gives

\[
a_n=(2n+15)\sum_{m=0}^n
\frac{(-1)^{n-m}(16+m)_{n-1}}{m!(n-m)!}M_m,
\qquad n\ge1.
\]

The requested three exact examples are

| \(N\) | \(a_N\) | Exact \(\zeta_{N+8}^{\mathrm{id}}\) |
| --- | --- | --- |
| 4 | \(11339/8250\) | \(12818/825\) |
| 12 | \(21253909/15015000\) | \(21253909/6483750\) |
| 16 | \(68213893351/49546613424\) | \(94338363145/51798732216\) |

The corresponding raw values at weights twenty and twenty-four are about \(3.27802722\) and \(1.82124850\). The weight-twelve entry is only a check of the full Jacobi functional; the quartic hard-core space begins at weight twenty. The exact-arithmetic [script](coefficient.py) reproduces this table and the constants in (12).

The full density contains additional cycle terms, and their projected functionals can interfere with the identity term. The triangle inequality cannot simply allocate the numerical margin in (12) to them. Furthermore the adjusted functional includes the independent quadratic Schur subtraction. These are the remaining limitations of this uniform component bound.
