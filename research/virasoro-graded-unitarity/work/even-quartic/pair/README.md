# Even pair bound

Status: complete analytic tail estimate, pending independent review. For even quasiprimary weight \(h\ge28\), the sum of the six lowest-pair projectors on \(\operatorname{Sym}^4D_2\) obeys

\[
\boxed{\qquad \sum_{i<j}P_{ij}\preceq\left(3+\frac1{1000}\right)I.\qquad}
\]

This controls an infinite range of weights. It does not assert positivity of the Virasoro Gram form on its own. The remaining finitely many low even weights belong to the separate quartic calculation.

## Compression

Fix total excitation \(N=h-8\), assumed even. Work first in the labelled tensor product \(D_2^{\otimes4}\), with its positive oscillator inner product. Let \(P=P_{12}\), let \(J=(I+(34))/2\), and let \(P_{\rm sym}\) symmetrize all four particles.

On the fully symmetric quasiprimary space,

\[
A:=\sum_{i<j}P_{ij}=6P_{\rm sym}PP_{\rm sym}.
\]

Its nonzero eigenvalues equal those of \(6PP_{\rm sym}P\). The latter vanishes outside the \((34)\)-symmetric part of the pair-ground range. On that part it is

\[
T=I+Q_0+4K,
\qquad
K=JK_0J,
\qquad
K_0=P(23)P.
\tag{1}
\]

Here \(Q_0=|\psi\rangle\langle\psi|\), where \(\psi\) is the unit double-pair quasiprimary in the \(12|34\) channel, with both pairs in their lowest \(D_4\). To see (1), average over the six placements of a chosen pair. The identity placement contributes \(I\), the four overlapping placements contribute \(K\), and the disjoint placement contributes \(Q_0\). The last sign is positive because interchange of the two \(D_4\) clusters acts by \((-1)^N=1\).

The three-particle pair-recoupling calculation gives the eigenvalues of \(K_0\), indexed by the excitation \(n\) of particles \(1,2,3\):

\[
r_n=(-1)^n\frac{(4)_n}{(8)_n},\qquad 0\le n\le N.
\tag{2}
\]

The \(n=0\) eigenspace is the triple-ground line. On its orthogonal complement,

\[
K_0\preceq\frac5{18}I.
\tag{3}
\]

Negative odd-\(n\) eigenvalues cause no difficulty for this upper bound.

## Triple channel

Let \(\phi\) be the unit quasiprimary with particles \(1,2,3\) in their triple ground channel \(D_6\), coupled to spectator 4. Put \(\phi'=(34)\phi\), and choose the phase of \(\psi\) so that \(b=\langle\psi,\phi\rangle\ge0\). Define

\[
s=b^2=\frac{(4)_N}{(12)_N}
=\frac{6652800}{\prod_{j=4}^{11}(N+j)},
\qquad
u=J\phi=\frac{\phi+\phi'}2.
\tag{4}
\]

The overlap formula in (4) is derived below as the \(n=0\) case of the endpoint weights. It also follows by a one-variable beta conditional average.

The following identities are exact:

\[
K_0\phi=\phi,
\qquad
K_0\phi'=b\psi,
\qquad
\langle\phi,\phi'\rangle=s.
\tag{5}
\]

For the middle identity, permutation \((23)\) takes the triple-ground state \(124\) into the triple-ground state \(134\). It retains pair \(34\) in its ground channel. Applying \(P_{12}\) therefore leaves a vector in the one-dimensional double-pair channel. Its coefficient is \(b\), because swapping the two pairs fixes \(\psi\) at even \(N\). The last identity follows by pairing the middle identity with \(\phi\) and using \(K_0\phi=\phi\).

Equations (1) and (5) give

\[
Ku=\frac12u+\frac b2\psi,
\qquad
Tu=3u+3b\psi,
\qquad
\|u\|^2=\frac{1+s}{2}.
\tag{6}
\]

In particular, the triple-ground channel has no coupling to vectors orthogonal to both \(u\) and \(\psi\).

## Endpoint weight

After combining the ground pair \(12\), the effective three representations have lowest weights \(4,2,2\). Let \(\Phi_n\) denote the unnormalized coupling basis obtained by first coupling \(D_4,D_2\) at excitation \(n\), then coupling the remaining \(D_2\) at excitation \(N-n\).

For two lowest weights \(a,b\), the polynomial \((x-y)^m\) has squared norm

\[
\mathcal N(a,b;m)
=\frac{m!(2a+2b+m-1)_m}{(2a)_m(2b)_m}.
\tag{7}
\]

This is obtained by expanding the binomial and applying Chu–Vandermonde to the diagonal monomial metric. Hence

\[
\|\Phi_n\|^2
=\mathcal N(4,2;n)\mathcal N(6+n,2;N-n),
\qquad
\|\psi_{\rm unnormalized}\|^2=\mathcal N(4,4;N).
\]

Projection of \(\Phi_n\) onto the ground channel of its last two factors is a multiple of \(\psi\). Its unnormalized coefficient is read off by setting those two polynomial variables to zero:

\[
d_{n,N}=\frac{(8+n)_{N-n}}{(12+2n)_{N-n}}.
\]

Indeed the ground-channel lift sends \(X^k\) to \(D^ku_n/(12+2n)_k\), where \(u_n=(x-y)^n\); its \(x^{n+k}\) coefficient is \((8+n)_k\). Therefore the squared overlap with the unit chain basis is

\[
w_{n,N}
=d_{n,N}^2
\frac{\mathcal N(4,4;N)}{
\mathcal N(4,2;n)\mathcal N(6+n,2;N-n)}.
\]

Simplifying the factorials gives the useful positive formula

\[
\boxed{\quad
w_{n,N}
=\frac{140N!}{(N+14)!}
(2n+11)(n+1)_3(n+8)_3
(N-n+1)_3(N+n+12)_3.
\quad}
\tag{8}
\]

These are squared coefficients in a complete orthonormal coupling basis, so they sum to one. Their \(n=0\) value is the \(s\) in (4).

Combining (2) and (8),

\[
\|K_0\psi\|^2=\sum_{n=0}^N r_n^2w_{n,N}.
\tag{9}
\]

This provides the needed norm estimate without constructing a growing four-particle Gram matrix.

## Decaying estimate

Write \(H_m=\sum_{j=1}^m1/j\). Since

\[
|r_n|=\frac{840}{(n+4)(n+5)(n+6)(n+7)},
\]

the elementary inequality

\[
\frac{(2n+11)(n+1)_3(n+8)_3}{[(n+4)_4]^2}
\le\frac2{n+1}
\tag{10}
\]

and pairwise multiplication give

\[
(N-n+1)_3(N+n+12)_3
\le(N+1)_3(N+12)_3.
\tag{11}
\]

For (10), after clearing the positive denominator the difference is a polynomial with coefficients

\[
9,\ 414,\ 7596,\ 72558,\ 391887,\ 1206468,\ 1984428,\ 1363680
\]

in descending powers \(n^7,\ldots,n^0\). For (11), pair the factors as \((N-n+j)(N+n+15-j)\), \(j=1,2,3\); each decreases as \(n\ge0\) increases.

Consequently

\[
\|K\psi\|^2\le\|K_0\psi\|^2\le R_N,
\qquad
R_N=\frac{197568000H_{N+1}}{\prod_{j=4}^{11}(N+j)}.
\tag{12}
\]

Both \(s\) and \(R_N\) decrease with \(N\). For \(R_N\), compare the harmonic-number ratio with the denominator ratio:

\[
\frac{H_{N+2}}{H_{N+1}}
=1+\frac1{(N+2)H_{N+1}}
<1+\frac8{N+4}
=\frac{N+12}{N+4}.
\]

At \(N=20\), the exact values obey

\[
s=\frac{11}{525915}<\frac1{45000},
\qquad
R_{20}=\frac{132006371}{58299571044}<\frac1{400}.
\tag{13}
\]

These rational endpoint inequalities and the polynomial inequality (10) are recorded in [certificate.py](certificate.py).

## Final block estimate

Normalize \(e=u/\|u\|\), and put

\[
\beta=\langle e,\psi\rangle
=\sqrt{\frac{2s}{1+s}},
\qquad
f=\frac{\psi-\beta e}{\sqrt{1-\beta^2}}.
\]

For \(N\ge20\), (12)–(13) imply

\[
\|Kf\|
\le\delta:=
\frac{\sqrt{R_N}+\beta(1+\beta)/2}{\sqrt{1-\beta^2}}
<\frac1{16}.
\tag{14}
\]

Here \(Ke=e/2+\beta\psi/2\) by (6). To check the final constant without decimal estimates, use \(\beta<1/150\), \(\sqrt{R_N}<1/20\), and \(\sqrt{1-\beta^2}>149/150\). The resulting upper bound is \(2401/44700<1/16\).

On \(\{e,f\}^{\perp}\), inequality (3) gives \(T\preceq19I/9\). The \(f\)-diagonal is at most \(2+4\delta\), and its off-diagonal coupling to this complement has norm at most \(4\delta\). The inequality \(2ab\le a^2+b^2\) therefore gives

\[
T|_{e^\perp}\preceq
\max\left(2+8\delta,\frac{19}{9}+4\delta\right)I
\preceq\frac52I.
\tag{15}
\]

Finally, (6) yields

\[
\langle e,Te\rangle=3+\frac{6s}{1+s},
\qquad
\|P_{e^\perp}Te\|^2
=\frac{18s(1-s)}{(1+s)^2}\le18s.
\]

The elementary two-block eigenvalue bound, with the complement bounded by (5/2), now gives

\[
\lambda_{\max}(T)
\le3+6s+\frac{18s}{3-5/2}
=3+42s
<3+\frac{42}{45000}
<3+\frac1{1000}.
\]

The nonzero-spectrum equivalence at the start transfers this estimate to (A), proving the stated all-weight tail bound.
