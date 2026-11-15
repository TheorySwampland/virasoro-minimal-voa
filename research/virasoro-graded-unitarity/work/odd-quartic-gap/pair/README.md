# Odd clustered pair reduction

**Status: exact operator reduction; the sharp bound \(14/9\) is now proved in [the Racah argument](../../q7-recoupling/racah/README.md), not independently reviewed.** Together with the [combined anchor estimate](../exterior/analytic.md), it completes the odd quasiprimary quartic argument for \(q=7\). The reduction below is algebraic. The bound uses an exact rational tail covering every odd degree from 29 onward, with exact finite certificates for the remainder.

## Space

Use the polynomial realization of \(D_\Delta\), with

\[
\|x^n\|^2=\frac{n!}{(2\Delta)_n},\qquad L_1=\partial_x.
\]

Fix an odd excitation degree \(N\), so the quartic quasiprimary weight is \(h=8+N\). Let \(\mathcal C_N\) consist of the symmetric, translation-invariant homogeneous polynomials \(F(x_1,x_2,x_3,x_4)\) of degree \(N\) that vanish whenever three coordinates coincide. This is the \(q=7\) clustered symbol space. Let \(P_{ij}\) project factors \(i,j\) onto their lowest \(D_4\) channel, and put \(A=\sum_{i<j}P_{ij}\).

## Odd disjoint pair identity

For every symmetric odd quasiprimary \(F\), translation invariance makes \(F(X,X,Y,Y)\) a multiple of \((X-Y)^N\). Interchanging the two pairs preserves \(F\) and changes this odd power's sign. Hence

\[
F(X,X,Y,Y)=0,\qquad P_{12}P_{34}F=0.
\]

The analogous identities hold for the other two perfect matchings. Since the disjoint pair projectors commute, their sum has quadratic form at most the identity on these vectors. Summing the three matchings proves

\[
A\preceq3I
\]

on the entire odd symmetric quasiprimary space, without clustering.

## Mixed-spin hard-core image

Restrict a clustered vector to a pair diagonal:

\[
(RF)(X,z,w)=F(X,X,z,w)=g(X,z,w).
\]

The target tensor product is \(D_4\otimes D_2\otimes D_2\), and \(g\) is symmetric in \(z,w\). Triple clustering gives \(g(X,X,w)=0\). Its first derivative in the third original coordinate also vanishes there: symmetry makes the three first derivatives equal, while their sum is the derivative of the identically zero triple-diagonal restriction. Therefore \((X-z)^2\) divides \(g\). The same argument gives \((X-w)^2\). The odd disjoint-pair identity gives \(g(X,Y,Y)=0\), and symmetry in \(z,w\) supplies a second-order zero. Consequently

\[
g\in\mathcal U_N:=(X-z)^2(X-w)^2(z-w)^2
\mathbb C[X,z,w]^{\mathfrak S_{\{z,w\}}}_{\text{translation-invariant},\,N-6}.
\]

Here the subscript denotes total degree after multiplication by the displayed degree-six factor. Equivalently, with \(a=X-(z+w)/2\) and \(b=(z-w)^2\), the remaining factor is a homogeneous polynomial in \(a,b\), with weighted degrees one and two, and is odd in \(a\).

The pair embedding adjoint to restriction is

\[
(E_{12}g)(x_1,x_2,x_3,x_4)
=\frac1{\mathrm B(4,4)}\int_0^1t^3(1-t)^3
g(tx_1+(1-t)x_2,x_3,x_4)\,dt.
\]

This is the lowest-pair embedding from [the cubic recoupling calculation](../../degree-three/racah/README.md). It maps \(\mathcal U_N\) into the intersection of all triple-ground kernels. For triples containing both indices 1 and 2, this follows from \(g(X,X,w)=0\). For a triple containing only one of those indices, the two spectator variables coincide, so the integrand vanishes by \(g(u,X,X)=0\). Thus symmetrizing \(E_{12}g\) gives a vector in \(\mathcal C_N\).

In particular, \(A\) preserves \(\mathcal C_N\). The adjoint of \(R:\mathcal C_N\to\mathcal U_N\) is \(R^*=P_{\rm sym}E_{12}\), without a further cluster projection.

## Exact transfer operator

Define on \(\mathcal U_N\)

\[
(K_zg)(X,z,w)=\frac1{\mathrm B(4,4)}\int_0^1t^3(1-t)^3
g(tX+(1-t)z,X,w)\,dt,
\]

\[
(K_wg)(X,z,w)=\frac1{\mathrm B(4,4)}\int_0^1t^3(1-t)^3
g(tX+(1-t)w,z,X)\,dt.
\]

The sum preserves \(\mathcal U_N\). Pair restriction of the six symmetrized pair embeddings gives

\[
A=6R^*R,\qquad 6RR^*=I+2K_z+2K_w.
\]

The disjoint embedding contributes zero because its integrand has the two spectator variables equal. These identities prove that the two displayed operators have the same nonzero spectrum. No surjectivity claim for \(R\) is needed.

Thus the desired estimate \(A\preceq14I/9\) is equivalent to

\[
\boxed{\quad K_z+K_w\preceq\frac5{18}I\quad\text{on every odd }\mathcal U_N.\quad}
\]

The equality includes possible zero eigenvalues of \(6RR^*\), which automatically satisfy the upper bound.

## Proved weaker estimate

On the \((X,z)\) channel of relative excitation \(j\), the recoupler \(K_z\) has eigenvalue

\[
R_j=(-1)^j\frac{(4)_j}{(8)_j}.
\]

This is the same three-particle recoupling coefficient as in the cubic calculation. The second-order zero at \(X=z\) removes channels \(j=0,1\). Therefore \(K_z\preceq5I/18\), and similarly for \(K_w\). Adding these separate estimates proves only

\[
K_z+K_w\preceq\frac59I,\qquad A\preceq\frac{19}{9}I.
\]

Obtaining the factor-of-two improvement for the sum requires the [Racah resolvent argument](../../q7-recoupling/racah/README.md). The two operators are not mutually orthogonal projections, so their separate bounds cannot simply be replaced by a maximum.

The same rigorous \(19/9\) estimate follows from the triangle relation: on a triple-ground-free vector, each triple's pair sum \(A_T\) obeys \(A_T^2\preceq(14/9)A_T\). Disjoint products vanish at odd total degree, giving \(A^2=\sum_TA_T^2-A\preceq(19/9)A\).

## Quartic margin

For \(t=-c_7=68/7\), the combined-anchor constant is \(\gamma=18+10/(t+1)=284/15\). The elementary pair bounds give

\[
\mathcal R_4\preceq\frac{87}{35}I+\frac{279}{70}A,
\qquad
\sum_{i<j}\eta(C_{ij})\preceq\frac97I+\frac{153}{70}A.
\]

The proved bound \(A\preceq14I/9\) gives \(\mathcal R_4\preceq304I/35\) and \(\sum\eta\preceq164I/35\). The resulting normalized quartic lower bound is strictly positive:

\[
6(t-2)\left(t+1-\frac{304}{35}\right)
-\frac{284}{15}\frac{164}{35}
=\frac{19028}{3675}>0.
\]

More generally any uniform bound \(A\preceq aI\) with \(a<36395/23057\approx1.57848\) suffices. The elementary value \(19/9\) does not meet this threshold; the sharp Racah estimate does. Including the quartic prefactor \(t(t+1)/6\) gives the raw oscillator lower bound \(646952/7203\).
