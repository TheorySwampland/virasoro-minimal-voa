# Connected operator frame and its summability requirement

The coherent-jet exclusion argument extends to arbitrary body number as an exact operator frame. Its sufficient summability condition is explicit in the primary blocks and the reduced-density spectra of their eigenvectors. It is substantially stronger than boundedness of each fixed-body operator. In particular, the [actual cubic two-current component](three-body-obstruction.md) fails this positive absolute-channel criterion, so summing the Gaussian components separately does not yet give an extensive bound for the connected cubic cumulant.

All metrics here are the positive oscillator metrics on \(\operatorname{Sym}^pD_2\). No comparison with the desired Shapovalov metric is assumed.

## Normalized body annihilator

Let \(\psi\in\operatorname{Sym}^m\mathcal J_N\) be a normalized \(m\)-body vector, where
\(\mathcal J_N=\operatorname{span}\{e_0,\ldots,e_N\}\subset D_2\).
In the orthonormal product basis define

\[
b_\psi=\frac1{\sqrt{m!}}
\sum_{i_1,\ldots,i_m}
\overline{\psi_{i_1\cdots i_m}}\,a_{i_1}\cdots a_{i_m}.
\tag{1}
\]

For \(s=0,\ldots,m\), let \(\rho_s\) be the normalized \(s\)-body reduced density of \(\psi\), with \(\rho_0=1\). Write \(d\Gamma_s(K)\) for the sum of \(K\) over unordered \(s\)-subsets; in particular \(d\Gamma_0(1)=I\). Bosonic normal ordering gives the exact identity

\[
[b_\psi,b_\psi^\dagger]
=\sum_{s=0}^{m-1}\binom ms\,d\Gamma_s(\rho_s).
\tag{2}
\]

To check the coefficient, a contraction of \(m-s\) annihilators with creators has
\(\binom m{m-s}^2(m-s)!/m!\) choices after the normalization in (1). The remaining normally ordered \(s\)-body expression is \(s!\,d\Gamma_s(\rho_s)\), leaving \(\binom ms\).

Put \(\mu_s=\|\rho_s\|_{\mathrm{op}}\), \(\mu_0=1\), and

\[
\Phi_\psi(L)=
\sum_{s=0}^{m-1}\binom ms\mu_s\binom Ls.
\tag{3}
\]

On an \(L\)-particle jet sector,
\(d\Gamma_s(\rho_s)\preceq\mu_s\binom LsI\).
If \(f_L=\|b_\psi\|^2\) on that sector, equation (2) yields

\[
f_L\le f_{L-m}+\Phi_\psi(L-m),\qquad
f_0=\cdots=f_{m-1}=0.
\tag{4}
\]

Thus, for \(m\le L\le J\),

\[
f_L\le
\left\lfloor\frac Lm\right\rfloor\Phi_\psi(L-m)
\le\frac Lm\Phi_\psi(J-m).
\tag{5}
\]

This estimate retains every reduced-density eigenvalue. When \(m=3\), purity gives \(\mu_2=\mu_1\), and the last term grows as a constant times \(\mu_1J^2\). For \(m=2\), explicitly summing (4) recovers the sharper pair estimate used in [cluster-exclusion](../cluster-exclusion/README.md).

## Coherent frame

The symmetric \(m\)-body oscillator representation decomposes as

\[
\operatorname{Sym}^mD_2
=\bigoplus_{N\ge0}D_{2m+N}\otimes\mathcal M_{m,N}.
\]

The multiplicity space consists of homogeneous symmetric translation-invariant polynomials of degree \(N\). Every normalized primary \(\psi\in\mathcal M_{m,N}\) lies in \(\operatorname{Sym}^m\mathcal J_N\). Let \(P_\psi\) project onto the global tower it generates. With
\(d\nu(z)=d^2z/[\pi(1-|z|^2)^2]\), the coherent resolution is

\[
P_\psi=(4m+2N-1)
\int_{\mathbb D}|U_z^{\otimes m}\psi\rangle
\langle U_z^{\otimes m}\psi|\,d\nu(z).
\tag{6}
\]

Its lift to \(p\)-particle space is therefore

\[
d\Gamma_m(P_\psi)
=(4m+2N-1)
\int_{\mathbb D}b_\psi(z)^\dagger b_\psi(z)\,d\nu(z).
\tag{7}
\]

For a \((k,2)\) clustered vector, the proved jet exclusion is
\(N_N(z)\le J=k(N+1)\), and the twirling identity is

\[
\int_{\mathbb D}N_N(z)\,d\nu(z)
=\frac{N+1}{3}\,pI.
\]

If \(J<m\), the annihilator vanishes on that cluster sector. Otherwise (5)–(7) imply the explicit form bound

\[
\langle d\Gamma_m(P_\psi)\rangle
\le p\,D_{m,N,k}(\psi)\,\|F\|^2,
\tag{8}
\]

\[
D_{m,N,k}(\psi)=
\frac{(4m+2N-1)(N+1)}{3m}
\Phi_\psi\bigl(k(N+1)-m\bigr).
\tag{9}
\]

No preservation of the cluster space by \(P_\psi\) is needed. The proof applies the occupation bound to the initial clustered vector before integrating.

## Exact sufficient criterion for a connected block

Let \(K_m\) be a self-adjoint globally invariant \(m\)-body operator. Diagonalize each finite primary block as

\[
K_m|_{\mathcal M_{m,N}}
=\sum_\alpha\kappa_{N,\alpha}
|\psi_{N,\alpha}\rangle\langle\psi_{N,\alpha}|.
\]

Its lift then has the absolute quadratic-form bound

\[
\left|\langle F,d\Gamma_m(K_m)F\rangle\right|
\le p\,\mathfrak C_{m,k}(K_m)\,\|F\|^2,
\tag{10}
\]

provided

\[
\mathfrak C_{m,k}(K_m)=
\sum_{N,\alpha}
|\kappa_{N,\alpha}|\,
D_{m,N,k}(\psi_{N,\alpha})<\infty.
\tag{11}
\]

This follows from the spectral expansion and nonnegative coherent integrands. A simpler but weaker sufficient condition is

\[
\sum_{N\ge0}(N+1)^{m+1}
\|K_m|_{\mathcal M_{m,N}}\|_1<\infty,
\tag{12}
\]

because all \(\mu_s\le1\). Thus the frame supplies a concrete weighted trace requirement, not an assertion that every connected kernel is local enough to satisfy it.

Rectangular connected blocks admit the analogous construction: decompose their primary maps by singular values, use the mixed coherent frame
\(|U_z^{\otimes m}\psi\rangle\langle U_z^{\otimes n}\phi|\), and apply Cauchy–Schwarz to the corresponding annihilators. When the remaining particle numbers agree, this yields a factor \(\sqrt{pq}\) between lengths \(p,q\), multiplied by the singular-value sum of the geometric means of the two frame constants. No positivity of a rectangular block is assumed.

## Clustered primaries need not have decaying Schmidt coefficient

For every integer \(r\ge0\), the three-body polynomial

\[
\psi_r(z)=\Delta_3(z)^2
\left[(z_1-z_2)^{2r}+
(z_1-z_3)^{2r}+
(z_2-z_3)^{2r}\right]
\tag{13}
\]

is symmetric, translation invariant, nonzero, and clustered. Its degree tends to infinity. Every monomial in each summand has some variable of degree at most four: the high power omits one variable, and the Vandermonde square has degree four in that variable. Thus the vector is supported in the spectral subspace \(N_4\ge1\).

After normalization, its one-body reduced density obeys

\[
\operatorname{Tr}(\Pi_4\rho_1)
=\frac13\langle N_4\rangle\ge\frac13,
\qquad
\|\rho_1\|_{\mathrm{op}}\ge\frac1{15}.
\tag{14}
\]

Consequently the pair proof's universal high-channel Schmidt decay cannot be replaced by a three-body statement using only clustering and total degree. Equation (13) is a separated spectator-plus-pair configuration in polynomial form. A successful higher-body estimate must resolve such cluster patterns or preserve cancellation between connected Gaussian terms.
