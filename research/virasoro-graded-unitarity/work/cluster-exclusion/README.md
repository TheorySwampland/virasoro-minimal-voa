# Linear pair bound from cluster exclusion

On the Yang Lee cluster sector of the positive oscillator space, the pair correction obeys the all-degree, all-weight quadratic-form bound

\[
0\preceq B_p=\sum_{i<j}r(\mathcal C_{ij})
\preceq49p\,I.
\tag{1}
\]

More generally, on the symmetric \((k,2)\) cluster sector, which vanishes whenever \(k+1\) variables coincide,

\[
B_p\preceq
\left[
(12+48\sqrt2)k+\frac{77}{15}(k-1)
\right]p\,I
\prec86kp\,I.
\tag{2}
\]

The Yang Lee case is \(k=1\). In the \((2,q)\) family the corresponding value is \(k=(q-3)/2\). These estimates concern the leading positive oscillator metric and the pair operator identified in the [cumulant reduction](../triple-form/cumulant.md); they do not prove positivity of the full Shapovalov Schur complement. Higher connected terms remain uncontrolled. The result is pending independent review.

## Positive model and jet occupation

Use the holomorphic discrete series \(D_2\), normalized so that

\[
\|z^m\|^2=\frac{m!}{(4)_m},\qquad
e_m(z)=\sqrt{\frac{(4)_m}{m!}}\,z^m
\]

is an orthonormal basis. Its \(p\)-particle bosonic space is \(\operatorname{Sym}^pD_2\). All estimates below use this positive form. Let \(a_m,a_m^\dagger\) be its bosonic annihilation and creation operators, and set

\[
\Pi_M=\sum_{m=0}^{M}|e_m\rangle\langle e_m|,
\qquad N_M=d\Gamma(\Pi_M).
\]

For a symmetric polynomial \(F\) divisible by \(\Delta_p^2\), its dependence on any selected \(s\) variables is divisible by their Vandermonde square. Every nonzero Taylor coefficient in those variables therefore has total degree at least \(s(s-1)\), with the remaining variables regarded as coefficient parameters.

Take \(s=M+2\). A product of \(s\) annihilation operators chosen among \(a_0,\ldots,a_M\) extracts selected-variable degree at most \(sM<s(s-1)\), hence kills \(F\). The positive occupation operator consequently has spectral support

\[
N_M\le M+1
\quad\text{on clustered vectors}.
\tag{3}
\]

This is a statement about the occupation support of each vector; the jet projection need not preserve the cluster sector. Equivalently the nonnegative falling factorial \((N_M)_{M+2}\) annihilates every clustered vector.

The cluster space is preserved by the diagonal \(SU(1,1)\) action. A disk automorphism multiplies a holomorphic wavefunction by nonvanishing one-variable factors and preserves coincidence of arguments. Therefore (3) holds in every transported jet space

\[
\Pi_M(z)=U_z\Pi_MU_z^*,\qquad N_M(z)=d\Gamma(\Pi_M(z)),
\]

where \(U_z\) carries the disk origin to \(z\).

For the general \((k,2)\) ideal, the minimum degree in \(s\) selected variables is

\[
\delta_k(s)=2\sum_{j=0}^{s-1}\left\lfloor\frac jk\right\rfloor.
\]

This follows from the admissible-partition basis, with \(\lambda_i-\lambda_{i+k}\ge2\), of the coincident-variable ideal in [Feigin–Jimbo–Miwa–Mukhin, sections 2.2 and 4.1](https://arxiv.org/html/math/0112127v1). Applying that basis degree by degree also works when the other variables are coefficient parameters. For \(s=k(M+1)+1\),

\[
\delta_k(s)=kM(M+1)+2(M+1)>sM,
\]

with difference \(M+2\). Thus

\[
N_M(z)\le k(M+1)
\quad\text{on every \((k,2)\) clustered vector}.
\tag{4}
\]

## A pair-annihilator estimate

Let \(A\) be a symmetric matrix supported in a finite jet space, with \(\operatorname{tr}(AA^*)=1\), and define

\[
b=\frac1{\sqrt2}\sum_{a,b} \overline{A_{ab}}\,a_a a_b,
\qquad s^2=\|A\|_{\mathrm{op}}^2.
\]

The corresponding normalized two-particle vector is
\(\sum A_{ab}e_a\otimes e_b\). The canonical commutator is

\[
[b,b^\dagger]=I+2d\Gamma(AA^*)
\preceq I+2s^2N_M.
\tag{5}
\]

On the \(N\)-particle sector of the jet Fock space, let \(f_N=\|b\|^2\). Since \(b\) lowers \(N\) by two, (5) gives

\[
f_N\le f_{N-2}+1+2s^2(N-2),\qquad f_0=f_1=0.
\]

Summing this recurrence yields

\[
b^\dagger b\preceq
\frac{N_M}{2}\left[1+s^2(N_M-2)\right].
\tag{6}
\]

For odd \(N\), the displayed bound is slightly weaker than the direct recurrence; the difference is \((1-s^2)/2\ge0\). Combining (6) with (4), on a clustered vector one obtains

\[
\langle b^\dagger b\rangle
\le
\frac12\left[1+s^2\bigl(k(M+1)-2\bigr)\right]
\langle N_M\rangle.
\tag{7}
\]

## Relative channel and Schmidt coefficient

The even relative channel \(M\ge0\) in \(\operatorname{Sym}^2D_2\) is a copy of \(D_\ell\), \(\ell=M+4\), whose lowest vector is the normalized polynomial \((z_1-z_2)^M\). In the orthonormal product basis it has coefficients only at \((a,M-a)\), with

\[
|c_a|^2
=
\frac{\binom Ma\binom{M+6}{a+3}}
{\binom{2M+6}{M+3}}.
\tag{8}
\]

The normalization follows from Vandermonde's binomial identity. These coefficients are symmetric and increase up to \(a=M/2\). Thus the largest squared Schmidt coefficient is

\[
s_M^2=
\frac{\binom M{M/2}\binom{M+6}{M/2+3}}
{\binom{2M+6}{M+3}}.
\tag{9}
\]

In particular \(s_0^2=1\), and for \(M=2j\ge2\),

\[
s_{2j}^2\le\frac1{\sqrt{j+1}}.
\tag{10}
\]

The elementary proof of (10), using two induction bounds for central binomial coefficients, is in [series-bound.md](series-bound.md). Its decay is essential: using only \(s_M^2\le1\) would leave a logarithmically divergent channel sum.

## Coherent integration

Use the invariant disk measure

\[
d\nu(z)=\frac{d^2z}{\pi(1-|z|^2)^2}.
\]

For the one-particle jet,

\[
\int_{\mathbb D}\Pi_M(z)\,d\nu(z)=\frac{M+1}{3}I.
\tag{11}
\]

For completeness, the integral of each transported rank-one monomial projection is invariant and hence scalar by irreducibility. Its vacuum matrix element is

\[
\frac{(4)_m}{m!}\int_0^1 t^m(1-t)^2\,dt=\frac13.
\]

Let \(P_\ell\) be the two-body projector onto \(D_\ell\), and \(b_M(z)\) the annihilator of its transported normalized lowest vector. The discrete-series coherent resolution gives

\[
P_\ell=(2\ell-1)\int_{\mathbb D}
|U_z^{\otimes2}\psi_M\rangle
\langle U_z^{\otimes2}\psi_M|\,d\nu(z).
\]

Consequently, on the \(p\)-particle sector,

\[
\sum_{i<j}P_{\ell,ij}
=(2M+7)\int_{\mathbb D}
b_M(z)^\dagger b_M(z)\,d\nu(z).
\tag{12}
\]

The \(1/\sqrt2\) annihilator normalization makes this exactly the sum over unordered pairs. Integrating (7), using (11) and \(d\Gamma(I)=pI\), gives the central estimate

\[
\left\langle\sum_{i<j}P_{M+4,ij}\right\rangle
\le
\frac{(2M+7)(M+1)}6
\left[1+s_M^2\bigl(k(M+1)-2\bigr)\right]
p\,\|F\|^2.
\tag{13}
\]

No invariance of the cluster subspace under an individual pair projector is required: (13) is a quadratic-form estimate on clustered vectors. The integrands are nonnegative, so the weak integrals and their sums can be interchanged by monotone convergence.

## Summing the interaction

The pair-Casimir interaction is

\[
r(\mathcal C)=\frac{288(\mathcal C-1)}
{\mathcal C(\mathcal C-2)(\mathcal C-6)}.
\]

On channel \(D_\ell\), its eigenvalue is

\[
r_\ell=
\frac{288(\ell^2-\ell-1)}
{(\ell-3)(\ell-2)(\ell-1)\ell(\ell+1)(\ell+2)}.
\]

For \(k=1\), the \(M=0\) channel vanishes by (3). Combining (13) with the scalar series estimate in [series-bound.md](series-bound.md) gives

\[
\begin{aligned}
\langle F,B_pF\rangle
&\le p\|F\|^2\sum_{j\ge1}
r_{2j+4}\frac{(4j+7)(2j+1)}6
\left[1+(2j-1)s_{2j}^2\right]\\
&<49p\|F\|^2.
\end{aligned}
\]

The sharper constant uses ten exact rational inequalities and an analytic tail estimate, certified by [series-certificate.py](series-certificate.py). A proof using only the tail envelope, with no finite prefix, already gives constant \(12+48\sqrt2<80\).

For general \(k\), the \(M=0\) contribution from (13) is

\[
r_4\frac76(k-1)p=\frac{77}{15}(k-1)p.
\]

For \(M=2j\ge2\), use

\[
1+s_{2j}^2\bigl(k(2j+1)-2\bigr)
\le k\left[1+\frac{2j+1}{\sqrt{j+1}}\right]
\le k\left[1+2\sqrt{j+2}\right].
\]

The scalar prefactor is at most \(24/(j+2)^2\), so the remaining sum is less than \(k(12+48\sqrt2)p\). This proves (2).

## Scope

Cluster exclusion has reduced the first connected correction from the previous independent-pair estimate of order \(p^2\) to order \(kp\), uniformly in conformal weight. The proof stays in the established positive oscillator Hilbert space throughout. It neither transfers a Jack or exterior-power metric nor identifies a new metric with the desired Shapovalov form.

For fixed \(q\), the new estimate still grows with \(p\). It removes the quadratic pair-counting barrier after quotienting, but does not itself control the full connected-cumulant expansion or prove all-degree graded positivity.
