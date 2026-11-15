# A three-body component that defeats the single-jet trace bound

The positive Gaussian summand in the actual connected cubic cumulant has an all-weight family with Rayleigh quotient bounded below by a positive constant times the fourth inverse power of the weight. This is too slow for the single-jet three-body coherent-frame criterion, whose weight grows as the fourth power. The same obstruction remains in its highest reduced-density refinement.

The conclusion concerns componentwise absolute estimation of the cumulant. It does not show that the full connected operator lacks an extensive bound: its other polarized Gaussian terms can cancel this contribution, and a frame adapted to separated particle groups may give a better estimate.

## Exact cubic decomposition

Use the [Gaussian determinant realization](../fermion-anchor/kernel.md), in Bochner coordinates:

\[
K_c(z,\bar w)=\det(I-Z(z)Z(w)^*)^{-c/2},
\qquad Z=Z_1+Z_2+Z_3+\cdots.
\]

Every \(Z_j\) is a symmetric matrix, homogeneous of degree \(j\). Expanding
\(F=-\tfrac12\log\det(I-ZZ^*)\) at bidegree \((3,3)\) gives

\[
\begin{aligned}
F_{33}(z,\bar w)
={}&\frac12\operatorname{Tr}\!\left(Z_3(z)Z_3(w)^*\right)\\
&+\operatorname{Tr}\!\left(
Z_1(z)Z_1(w)^*Z_2(z)Z_2(w)^*
\right)\\
&+\frac16\operatorname{Tr}\!\left(
Z_1(z)Z_1(w)^*
\right)^3.
\end{aligned}
\tag{1}
\]

For the middle term, the four contributions from \(\tfrac14\operatorname{Tr}(ZZ^*)^2\) reduce to two by cyclicity and then agree by transposition, because the \(Z_j\) are symmetric. The first term is a positive Gram kernel. The other displayed kernels are polarized trace expressions; positivity of their values on a coherent diagonal does not imply positivity as operators on all cubic tensors.

Let \(W_3\) be the two-current component of the cubic Bochner lift, with its positive absolute current-sector norm. The first operator in (1) is

\[
\mathcal P_{33}=\frac12W_3^*W_3.
\tag{2}
\]

At every even quasiprimary weight its target is the one-dimensional two-current quasiprimary space, so its restriction to the clustered quasiprimary space has rank at most one.

## A clustered family with a low-mode spectator

For even \(n\ge2\), put

\[
\psi_n(z_1,z_2,z_3)
=\Delta_3(z)^2
\left[
(z_1-z_2)^n+(z_1-z_3)^n+(z_2-z_3)^n
\right].
\tag{3}
\]

It is symmetric, translation invariant, and in the Yang Lee cluster ideal. Its polynomial degree is \(M=n+6\), so its conformal weight is \(h=n+12\).

Each summand contains one variable only through \(\Delta_3^2\), which has degree four in that variable. Thus every monomial of \(\psi_n\) has at least one variable of degree at most four. In the three-particle oscillator space,

\[
\psi_n\in\operatorname{ran}\mathbf1_{\{N_4\ge1\}},
\qquad
N_4=d\Gamma(\Pi_4),\quad
\Pi_4=\sum_{j=0}^4|e_j\rangle\langle e_j|.
\tag{4}
\]

This is spectral support, not merely an expectation bound.

## Lower bound for the actual two-current map

The [normalized Volterra formula](../fermion-anchor/volterra/README.md) gives, for a cubic quasiprimary \(f\) of weight \(h\),

\[
\frac{\|W_3f\|^2}{\|f\|^2}
=
\frac{972B_h}{(h-1)^2}
\frac{|T_3(f)|^2}{\|f\|^2},
\qquad
B_h=\binom{2h-2}{h-2},
\tag{5}
\]

\[
T_3(f)=\int_{[0,1]^3}\operatorname{per}_2G(t)\,f(t)\,dt,
\qquad
G(s,t)=\min(s,t)(1-\max(s,t)).
\]

For real \(t_i\), the function \(\psi_n\) is nonnegative because \(n\) is even. There is consequently no cancellation in this integral.

Write \(t_1=a,\ t_2=1-d,\ t_3=b\), and restrict to

\[
0\le a,d\le\frac1{4(n+1)},\qquad
\frac13\le b\le\frac23.
\]

On this region, the two distances involving \(b\) are at least \(1/4\), and \(1-a-d\ge1-1/(2(n+1))\). Bernoulli's inequality bounds \((1-a-d)^n\) below by \(1/2\). Hence \(\psi_n\ge1/1024\). The identity-permutation term in the permanent gives

\[
\operatorname{per}_2G\ge8\prod_i t_i(1-t_i)\ge\frac49ad.
\]

Integrating over the displayed region proves

\[
T_3(\psi_n)\ge
\frac1{7077888\,(n+1)^4}.
\tag{6}
\]

The constant is deliberately coarse; its positivity and independence of \(n\) are what matter.

The ambient oscillator norm has an elementary upper bound. On the unit polydisk, \(|\Delta_3|^4\le2^{12}\), and \(|u+v+w|^2\le3(|u|^2+|v|^2+|w|^2)\). Therefore

\[
\|\psi_n\|^2
\le9\cdot2^{12}\,\|(z_1-z_2)^n\|^2.
\]

Vandermonde summation in the \(D_2\) monomial norm yields exactly

\[
\|(z_1-z_2)^n\|^2
=\frac{36n!}{(n+6)!}
\binom{2n+6}{n+3}
\le C\,4^n(n+1)^{-13/2}
\tag{7}
\]

for an absolute constant \(C\). For example, the central-binomial induction bound already used in the pair estimate gives \(C=2304\).

Conversely, the lower central-binomial bound gives

\[
\frac{B_{n+12}}{(n+11)^2}
\ge c\,4^n(n+1)^{-5/2}
\tag{8}
\]

with an absolute \(c>0\). Combining (5)–(8) proves

\[
\frac{\langle\psi_n,\mathcal P_{33}\psi_n\rangle}
{\|\psi_n\|^2}
\ge c_0(n+1)^{-4}
\qquad(n\ge2\text{ even})
\tag{9}
\]

for some \(c_0>0\). In particular, the rank-one block is nonzero at every weight in this family.

## Consequence for the trace criterion

Write the clustered quasiprimary block as

\[
\mathcal P_{33,h}=\lambda_n|u_n\rangle\langle u_n|,
\qquad \|u_n\|=1,\qquad h=n+12.
\]

Equation (9) implies \(\lambda_n\ge c_0(n+1)^{-4}\). Thus

\[
\sum_{n\ge2\atop n\ {\rm even}}(n+6)^4
\operatorname{Tr}|\mathcal P_{33,n+12}|=\infty.
\tag{10}
\]

The crude three-body coherent-frame criterion with its fourth-power jet weight cannot establish extensivity of this positive component.

There is also a reduced-density obstruction. Let \(\rho_s(u_n)\) denote the trace-one \(s\)-body reduced density matrix. By (4) and Cauchy–Schwarz,

\[
\lambda_n
\langle u_n,\mathbf1_{\{N_4\ge1\}}u_n\rangle
\ge c_0(n+1)^{-4}.
\]

Since \(N_4\ge\mathbf1_{\{N_4\ge1\}}\),

\[
\operatorname{Tr}(\Pi_4\rho_1(u_n))
=\frac13\langle u_n,N_4u_n\rangle.
\]

The jet dimension is five, so

\[
\lambda_n\|\rho_1(u_n)\|_{\rm op}
\ge\frac{c_0}{15}(n+1)^{-4}.
\tag{11}
\]

For a pure three-body vector, the one- and two-body reduced density matrices have the same nonzero eigenvalues. Consequently the same lower bound holds with \(\rho_2\), and the highest-reduced-density term

\[
\sum_{n\ge2\atop n\ {\rm even}}(n+6)^4
\lambda_n\|\rho_2(u_n)\|_{\rm op}
\]

also diverges. This does not claim a uniform positive lower bound for \(\|\rho_1(u_n)\|_{\rm op}\) alone: only its product with the channel eigenvalue has been bounded below.

## Remaining route

The family (3) retains a low-mode spectator while the other particles carry arbitrarily large relative excitation. A coherent frame based only on the total degree places all three particles in a jet growing with that excitation and charges the spectator the same large occupation factor. That is precisely the lost information detected by (10)–(11).

A useful replacement must either separate such particle groups in its frame or estimate the full expression (1) before taking absolute values. The result above rules out the stated single-jet componentwise summability route; it does not rule out an extensive bound for the full connected cumulant.
