# A recursive spectator frame and the first cubic edge

The coherent frame can separate one spectator from an interacting group instead of placing every particle in one large jet. This gives an exact all-body recursive inequality. For the actual cubic two-current Gaussian map, it makes every fixed spectator-excitation edge summable. Nevertheless, the natural absolute ordered-channel envelope still diverges logarithmically when all scales are included. The latter statement concerns the full Volterra functional before projection onto all three clustering constraints.

All forms are the positive oscillator forms. No identification with the Shapovalov metric is used.

## One-spectator recursion

Let \(\phi\) be a normalized global primary of weight \(\ell\) in \(\operatorname{Sym}^{m-1}D_2\), and let

\[
\phi_r=\frac{L_{-1}^r\phi}{\sqrt{r!(2\ell)_r}}
\]

be its normalized tower. Couple this \(D_\ell\) to a distinguished spectator \(D_2\) at relative excitation \(L\). The normalized primary of weight \(H=\ell+2+L\) is

\[
\psi=\sum_{s=0}^{L}c_s\,\phi_{L-s}\otimes e_s,
\]

where \(c_s\) has sign \((-1)^s\) and

\[
|c_s|^2=
\frac{\binom Ls(2\ell)_L(4)_L}
{(2\ell)_{L-s}(4)_s(2\ell+L+3)_L}.
\tag{1}
\]

This is a normalized vector in the ordered tensor product \(D_\ell\otimes D_2\), not generally a fully symmetric \(m\)-body vector. Let \(\Pi_{\rm sym}\) be full symmetrization and define the positive compressed tower operator

\[
\widetilde P_\psi=\Pi_{\rm sym}P_\psi\Pi_{\rm sym}.
\]

It need not be an orthogonal projection. The normalized annihilator satisfies exactly

\[
b_{\Pi_{\rm sym}\psi}
=\frac1{\sqrt m}
\sum_{s=0}^{L}\overline{c_s}\,a_s b_{\phi_{L-s}}.
\tag{2}
\]

The factor \(m^{-1/2}\) comes from the ratio of the \(m!\) and \((m-1)!\) annihilator normalizations; symmetrizing the tensor does not change the commuting annihilation product.

Suppose \(F\) is a \((k,2)\) clustered vector. Contracting any particles leaves the remaining variables clustered. In particular \(b_{\phi_{L-s}}F\) is still clustered. Jet exclusion therefore implies

\[
\|a_s b_{\phi_{L-s}}F\|^2
\le k(s+1)\|b_{\phi_{L-s}}F\|^2.
\tag{3}
\]

The same statement holds after any common disk transformation. Minkowski's inequality in the space of vector-valued square-integrable functions on the disk gives

\[
\begin{aligned}
\left(\int\|b_{\Pi_{\rm sym}\psi}(z)F\|^2d\nu(z)\right)^{1/2}
&\le
\sqrt{\frac km}\sum_s|c_s|\sqrt{s+1}\\
&\quad\times
\left(\int\|b_{\phi_{L-s}}(z)F\|^2d\nu(z)\right)^{1/2}.
\end{aligned}
\]

The coherent twirl of every normalized \(K\)-type \(\phi_r\) in the same \(D_\ell\) is identical:

\[
\int |U_z\phi_r\rangle\langle U_z\phi_r|\,d\nu(z)
=\frac{P_\phi}{2\ell-1}.
\tag{4}
\]

For example its lowest-vector matrix element is
\((2\ell)_r/r!\int_0^1t^r(1-t)^{2\ell-2}dt=1/(2\ell-1)\); invariance fixes the operator. Thus

\[
\boxed{
\left\langle d\Gamma_m(\widetilde P_\psi)\right\rangle_F
\le
\frac{k(2H-1)}{m(2\ell-1)}
\left(\sum_{s=0}^{L}|c_s|\sqrt{s+1}\right)^2
\left\langle d\Gamma_{m-1}(P_\phi)\right\rangle_F.
}
\tag{5}
\]

This is a genuine recursive inequality. In particular the intermediate group can be bounded in its own relative channel, without charging its high degree to the spectator.

## Cubic specialization

For a two-particle relative channel \(M\ge0\), \(M\) even, take \(\ell=M+4\) and let \(\phi\) be its normalized lowest vector. The pair-exclusion coefficient is

\[
D_{2,M,k}
=\frac{(2M+7)(M+1)}6
\left[1+s_M^2\bigl(k(M+1)-2\bigr)\right],
\]

with the coefficient zero if jet exclusion annihilates the channel. For Yang Lee this removes \(M=0\). Equation (5) supplies

\[
D_{3;M,L,k}
=\frac{k(2M+2L+11)}{3(2M+7)}
\left(\sum_{s=0}^{L}|c_s|\sqrt{s+1}\right)^2D_{2,M,k}.
\tag{6}
\]

At fixed \(L\), \(|c_L|^2\to1\) as \(M\to\infty\), so

\[
\frac{D_{3;M,L,k}}{D_{2,M,k}}
\longrightarrow\frac{k(L+1)}3.
\tag{7}
\]

Since \(D_{2,M,k}=O_k(M^{5/2})\), this replaces the previous fourth-power weight by \(O_{k,L}(M^{5/2})\) on a fixed spectator edge.

## Exact cubic coefficient in this basis

Let

\[
G_M=\|(z_1-z_2)^M\|^2
=\frac{36M!}{(M+6)!}\binom{2M+6}{M+3},
\]

\[
h_L^{(\ell)}(u,v)
=\sum_{a=0}^{L}
\frac{(\ell)_a(\ell)_{L-a}}{a!(L-a)!}u^a v^{L-a}.
\]

The normalized ordered pair-spectator primary is the polynomial

\[
f_{M,L}(z)=
\frac{C_{M,L}}{\sqrt{G_M}}(z_1-z_2)^M
h_L^{(\ell)}(z_1-z_3,z_2-z_3),
\]

\[
C_{M,L}^2=
\frac{L!(4)_L}{(2\ell)_L(2\ell+L+3)_L},
\qquad \ell=M+4.
\tag{8}
\]

Expanding the global raising operator on the pair tower gives (8) directly from (1). Its total weight is \(h=M+L+6\).

Define

\[
I_{M,L}=\int_{[0,1]^3}\operatorname{per}_2G(t)\,
(t_1-t_2)^M
h_L^{(\ell)}(t_1-t_3,t_2-t_3)\,dt.
\]

The exact squared coefficient of the actual two-current map is

\[
a_{M,L}^2:=\|W_3f_{M,L}\|^2
=\frac{972B_h}{(h-1)^2}
\frac{C_{M,L}^2}{G_M}|I_{M,L}|^2,
\qquad
B_h=\binom{2h-2}{h-2}.
\tag{9}
\]

The functional is symmetric, so it automatically acts on the full symmetrization of \(f_{M,L}\). No normalization of that compressed vector has been inserted. Reflection \(t_i\mapsto1-t_i\) shows \(a_{M,L}=0\) for odd \(L\).

For \(L=0\), the cube integral is explicitly

\[
I_{M,0}=
\frac{8(M^2+15M+32)}
{3(M+1)(M+2)(M+3)(M+4)(M+7)(M+8)}.
\tag{10}
\]

Substitution into (9) gives

\[
\boxed{
a_{M,0}^2=
\frac{768(2M+7)(2M+9)(M^2+15M+32)^2}
{(M+1)(M+2)(M+3)(M+4)^2(M+5)(M+7)^2(M+8)^2}.
}
\tag{11}
\]

The [exact scalar certificate](multicluster-certificate.py) derives (10) by simplex monomial integration, and checks the simplification (11). It does not sample weights.

## Every fixed spectator edge is summable

For fixed even \(L\), finite polynomial expansion and beta integrals yield

\[
I_{M,L}
=\frac{8}{L!(L+1)(L+3)}M^{L-4}
\bigl(1+O_L(M^{-1})\bigr).
\tag{12}
\]

To see its leading coefficient, place the pair at opposite endpoints and the spectator at \(b\in(0,1)\). The identity-permutation part of the permanent is \(8ad\,b(1-b)\) to leading order in the endpoint distances \(a,d\). Also

\[
h_L^{(M+4)}(-b,1-b)
=\frac{M^L}{L!}(1-2b)^L+O_L(M^{L-1}).
\]

The two orientations of the pair contribute

\[
\frac{16M^{L-4}}{L!}
\int_0^1b(1-b)(1-2b)^L\,db
=\frac{8M^{L-4}}{L!(L+1)(L+3)}.
\]

Terms where the spectator lies outside the pair are \(O_L(M^{L-6})\). These assertions can be read purely algebraically: on each ordered chamber the permanent and the fixed-\(L\) polynomial are finite sums, and their simplex beta integrals are rational functions of \(M\).

Combining (12) with (8), (9), and the central-binomial asymptotic gives

\[
\boxed{
a_{M,L}^2=
\frac{4608(L+2)}{(L+1)(L+3)}
M^{-4}\bigl(1+O_L(M^{-1})\bigr).
}
\tag{13}
\]

For \(L=0\), (13) agrees with the exact leading coefficient \(3072\) in (11). Equations (6)–(7) therefore prove

\[
\sum_{M\ge2\atop M\ {\rm even}}
a_{M,L}^2D_{3;M,L,k}<\infty
\quad\text{for every fixed even }L.
\tag{14}
\]

Thus the recursive frame genuinely repairs each separated spectator edge that defeated the single-jet estimate.

## The natural all-scale envelope diverges

In the orthonormal ordered pair-spectator decomposition, the Riesz vector of \(W_3\) has coefficients \(a_{M,L}\). A sufficient bound for the full positive Gaussian component is

\[
\frac12\sum_{N\ge0}
\left(
\sum_{M+L=N\atop M,L\ {\rm even}}
|a_{M,L}|\sqrt{D_{3;M,L,k}}
\right)^2<\infty.
\tag{15}
\]

For Yang Lee, \(M=0\) can be omitted because its annihilator kills clustered vectors. The sum inside each square retains the cross terms between the ordered channels of the same global weight.

The divergence can be proved without extending the asymptotic expansion uniformly. Let \(X\) have the beta distribution \(\operatorname{Beta}(\ell,\ell)\), and define the unnormalized coupled polynomial

\[
\chi_{M,L}(z)
=(z_1-z_2)^M
\mathbb E\left[
\bigl(Xz_1+(1-X)z_2-z_3\bigr)^L
\right].
\tag{16}
\]

The beta moments give \(h_L^{(\ell)}=(2\ell)_L/L!\) times the expectation in (16). Its exact norm is

\[
\|\chi_{M,L}\|^2
=G_M\frac{6}{(L+1)(L+2)(L+3)}R_{M,L},
\]

\[
R_{M,L}
=\frac{(2\ell+L+3)_L}{(2\ell)_L}
=\prod_{j=0}^{L-1}\left(1+\frac{L+3}{2\ell+j}\right).
\tag{17}
\]

Take even \(L\ge2\) and even \(M\ge16(L+1)^2\). Then

\[
1\le R_{M,L}\le
\exp\left(\frac{L(L+3)}{2\ell}\right)<2.
\tag{18}
\]

For real variables and even \(L\), Jensen's inequality gives

\[
\mathbb E\left[
\bigl(Xz_1+(1-X)z_2-z_3\bigr)^L
\right]
\ge
\left(\frac{z_1+z_2}{2}-z_3\right)^L.
\]

In the Volterra integral, put \(t_1=a,\ t_2=1-d,\ t_3=b\), and restrict to

\[
0\le a,d\le\alpha=\frac1{8(M+1)},\qquad
\frac1{8(L+1)}\le b\le\frac1{4(L+1)}.
\]

Bernoulli's inequality implies \((1-a-d)^M\ge3/4\) and
\(((1+a-d)/2-b)^L\ge2^{-L}/4\). The identity-permutation term gives
\(\operatorname{per}_2G\ge adb\). Integrating over this region therefore proves, with an absolute \(c>0\),

\[
T_3(\chi_{M,L})
\ge c\,2^{-L}(M+1)^{-4}(L+1)^{-2}.
\tag{19}
\]

The polynomial and the permanent are nonnegative on the real cube, so dropping the rest of the cube does not lose a cancellation.

The pair norm and target norm obey the elementary central-binomial bounds

\[
G_M\le C\,4^M(M+1)^{-13/2},
\qquad
\frac{B_{M+L+6}}{(M+L+5)^2}
\ge c\,4^{M+L}(M+1)^{-5/2}
\]

in the indicated region. Combining these with (17)–(19) and the normalized Volterra formula proves the uniform lower bound

\[
a_{M,L}^2\ge
\frac{c}{(M+1)^4(L+1)}
\qquad\bigl(M\ge16(L+1)^2\bigr).
\tag{20}
\]

The cost of the recursive frame has a corresponding lower bound. The endpoint Clebsch–Gordan coefficient is \(|c_L|^2=R_{M,L}^{-1}\ge1/2\). Also the elementary central-binomial bounds imply
\(s_M^2\ge1/(4\sqrt M)\), hence \(D_{2,M,1}\ge M^{5/2}/24\). Since the ratio of formal degrees in (6) is at least one,

\[
D_{3;M,L,1}\ge
\frac{(L+1)M^{5/2}}{144}.
\tag{21}
\]

Thus the diagonal part of (15) dominates

\[
c\sum_{L\ge2\atop L\ {\rm even}}
\sum_{M\ge16(L+1)^2\atop M\ {\rm even}}M^{-3/2}.
\]

The inner sum is bounded below by a positive constant times \((L+1)^{-1}\), so the double sum diverges. Since every term inside the absolute-channel square in (15) is nonnegative, its full sum diverges as well.

This is a failure of the specified envelope, not a divergence of the operator itself. The ordered primaries \(f_{M,L}\) enforce the selected pair's clustering but do not enforce the other two diagonal conditions. Their coefficients describe the full Volterra functional. Projection of its Riesz vector into the full \(\Delta_3^2\) sector may redistribute or cancel these coefficients; that projected two-parameter behavior has not been determined here.

The completed result is therefore an exact all-body recursive frame, convergent fixed-spectator cubic edges, and a rigorous marginal obstruction to the natural unprojected absolute ordered-channel sum. A successful continuation must preserve more of the simultaneous clustering or avoid the absolute-channel triangle inequality.
