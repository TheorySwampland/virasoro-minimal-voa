# Exact Racah row and uniform tail

**Status: complete symbolic tail argument, not independently reviewed.** On the odd mixed-spin clustered space in [the pair reduction](../../../odd-quartic-gap/pair/README.md), the following bounds hold:

\[
K_z+K_w<\frac27 I\quad(N\ge27\text{ odd}),\qquad
K_z+K_w<\frac9{32}I\quad(N\ge35\text{ odd}).
\]

These are uniform statements covering all larger weights. They follow from an exact finite-degree polynomial certificate, rather than an extrapolation from eigenvalue computations. Together with an exact finite-prefix argument, either gives a bound strong enough for the \(q=7\) odd quartic comparison. This note supplies the tail; the prefix is handled separately.

## Coupled basis

Use the tensor product \(D_4\otimes D_2\otimes D_2\) with coordinates \((X,z,w)\). Put

\[
v_j=(X-z)^j,\qquad
\mathscr D=X^2\partial_X+8X+z^2\partial_z+4z,
\]

\[
\phi_j=\sum_{a=0}^{N-j}\binom{N-j}{a}(-w)^{N-j-a}
\frac{\mathscr D^a v_j}{(12+2j)_a},\qquad 0\le j\le N.
\]

These are the orthogonal quasiprimary vectors obtained by first coupling \((X,z)\). Their squared norms are

\[
h_j=\frac{j!(11+j)_j}{(8)_j(4)_j},\qquad
d_j=h_j\frac{(N-j)!(N+j+15)_{N-j}}{(12+2j)_{N-j}(4)_{N-j}}.
\]

Let \(U\) interchange \(z,w\), and write

\[
C_{jk}=\left\langle\frac{\phi_j}{\sqrt{d_j}},
U\frac{\phi_k}{\sqrt{d_k}}\right\rangle.
\]

Thus \(C\) is a real symmetric orthogonal matrix. In this basis \(K_z\) is diagonal with entries \(R_j=(-1)^j(4)_j/(8)_j\), and \(K_w=UK_zU\).

## Row formula

Set

\[
x=N(N+15),\qquad y=k(k+11),\qquad
Q=36x^2-576x-117xy+91y^2+780y.
\]

Direct coefficient extraction from the coupled polynomials gives

\[
w_k:=C_{0k}^2=
\frac{1320(2k+11)(k+1)_{10}(k+4)_4
(N+k+12)_3(N-k+1)_3}
{(N+1)_{11}(N+4)_{11}},
\]

\[
\boxed{\quad C_{2k}^2=w_k
\frac{8281(N+2)(N+3)}{N(N-1)(N+12)(N+13)(N+15)(N+16)}
\left[\frac{Q}{182(N+2)(N+3)}\right]^2.\quad}
\]

The signed diagonal entry, for odd \(N\), is

\[
C_{22}=-\frac{119750400\,[18x^2-1809x+40898]}{(N+2)_{12}}.
\]

Here is a finite-sum derivation that also provides all other overlaps. The adjoint projection to the pair channel \(j\), normalized to send \(v_j\) to one, is the transvectant

\[
\frac1{h_j}\sum_{r=0}^j
\frac{(-1)^{j-r}\binom jr}{(8)_r(4)_{j-r}}
\partial_X^r\partial_z^{j-r}\Big|_{X=z}.
\]

Apply it to \(U\phi_k\) and evaluate the remaining quasiprimary at pair coordinate zero and \(w=1\). Writing \(u_{jk}=\langle\phi_j,U\phi_k\rangle/d_j\), this yields

\[
u_{jk}=\frac{(-1)^{j+1}j!(11+2k)!}{h_j}
\sum_{r=0}^j\sum_{s=0}^{\min(k,r)}
\frac{\binom{N-k}{j-r}\binom{k}{s}(-1)^{k-s}
\binom{N-k-j+r}{r-s}}
{(8)_s(4)_{j-r}(3+k-s)!(N-j+4)_{k+r+8}}.
\]

Terms with an out-of-range combinatorial choice vanish. The normalized entry is \(C_{jk}=u_{jk}\sqrt{d_j/d_k}\). For \(j=0,2\), the displayed row formula follows by simplifying these finite sums. In particular \(u_{2k}/u_{0k}=Q/[182(N+2)(N+3)]\) and the remaining prefactor is \(d_2/d_0\). This derivation is implemented with exact rational arithmetic in [overlap.py](overlap.py).

## Positive-part comparison

A vector in the clustered space obeys \(Ug=g\) and has no \(j=0\) component. Discarding the negative odd-channel eigenvalues gives

\[
\langle g,(K_z+K_w)g\rangle
\le2\langle g,D_+g\rangle,
\qquad
D_+=\operatorname{diag}_{j\ge2,\ j\text{ even}}R_j.
\]

The nonzero spectrum of the right-hand compression to \(U=1\) is that of

\[
G=D_++\sqrt{D_+}\,U\sqrt{D_+}.
\]

Separate its \(j=2\) row and column. Its upper-left entry is \(r(1+C_{22})\), where \(r=5/18\). Its remaining block is bounded above by \(2R_4I=7I/33\). Its off-diagonal column has squared norm

\[
rS_N,\qquad S_N=\sum_{\substack{4\le k\le N-1\\ k\text{ even}}}R_kC_{2k}^2.
\]

Consequently a sufficient condition for \(G<\lambda I\), with \(\lambda>7/33\), is

\[
\mathfrak D_\lambda(N):=
\left[\lambda-r(1+C_{22})\right]
\left(\lambda-\frac7{33}\right)-rS_N>0.
\]

This is the scalar Schur-complement estimate. The same inequality automatically makes its first factor positive because \(S_N\ge0\).

## Polynomial certificate

The row formula turns the entire weighted tail into a finite polynomial sum. Namely,

\[
S_N=\frac{277200}{D(N)}
\sum_{\substack{4\le k\le N-1\\k\text{ even}}}
(2k+11)(k+1)_{10}(N+k+12)_3(N-k+1)_3Q^2,
\]

\[
D(N)=(N+1)_{11}(N+4)_{11}
N(N-1)(N+2)(N+3)(N+12)(N+13)(N+15)(N+16).
\]

The summand has degree 25 in \(k\). Write \(N=2m+1\), \(k=2\ell\), expand in powers of \(\ell\), and use the exact identity

\[
\sum_{\ell=2}^m\ell^a
=\frac{B_{a+1}(m+1)-B_{a+1}(2)}{a+1}
\]

for Bernoulli polynomials. This gives a rational expression for \(\mathfrak D_\lambda(2m+1)\), with a positive denominator and a numerator of degree 24.

For \(\lambda=2/7\), substituting \(m=u+13\) gives 25 strictly positive numerator coefficients. For \(\lambda=9/32\), substituting \(m=u+17\) gives 25 strictly positive numerator coefficients. Therefore these numerators are strictly positive for every real \(u\ge0\), proving the claimed all-weight tail bounds.

The exact row sum, factored positive denominators, numerator expressions and all shifted integer coefficients are saved in [tail-certificate.json](tail-certificate.json). They are generated by [derive_tail.py](derive_tail.py), which performs only exact symbolic operations and explicitly checks every shifted coefficient. Reproduce it with

```sh
uv run --with sympy python research/virasoro-graded-unitarity/work/q7-recoupling/racah/formula/derive_tail.py
```

This proves \(A<11I/7\) for all odd \(N\ge27\), and \(A<25I/16\) for all odd \(N\ge35\), using \(A=I+2(K_z+K_w)\) on the nonzero pair-image spectrum. Both constants are below the quartic threshold \(36395/23057\). The sharper conjectural \(A\le14I/9\) is not established by this comparison.
