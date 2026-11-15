# Length-two positivity

Status: complete all-weight proof for filtration degrees \(p\le2\), with an independent global-block derivation of the norm formula. This result has an antecedent in [LeanVOA v1.0, Chapter 19, “Length-two positivity”](https://github.com/Fedor-Popov/Lean_VOA/blob/v1.0/Notes/Textbook/chapters/L19.tex), associated with [Popov–Rastelli, arXiv:2611.06616v1](https://arxiv.org/abs/2611.06616v1). The antecedent was located during this exploration; no novelty is claimed for the theorem.

## Statement

For every \(c=c_q=13-12/q-3q\), odd \(q\ge5\), every weight \(h\), and \(p\le2\), the restriction of the prescribed \(B_h\) to \(G_pV_q\cap V_{q,h}\) is nondegenerate. Its orthogonal layer of filtration degree \(p\) has sign \((-1)^p\).

By the [form reduction](form-reduction.md), it suffices to prove the assertion for the ordinary Shapovalov form \(S\).

## Quasiprimary

First work in the universal vacuum Virasoro module. For each even \(h\ge4\), define

\[
C_h=L_{-(h-2)}L_{-2}\Omega,
\qquad
x_h=P_h C_h,
\]

where the projection onto \(\ker L_1\) along \(L_{-1}V_{h-1}\) is

\[
P_h=\sum_{j\ge0}\frac{(-1)^j\Gamma(2h-j-1)}{j!\Gamma(2h-1)}L_{-1}^jL_1^j.
\]

The sum is finite on weight \(h\). The potentially problematic far-end denominator is never needed, since \(V_1=0\). The formula follows by applying \(L_1\), using

\[
L_1L_{-1}^jw=L_{-1}^jL_1w+j(2\operatorname{wt}(w)+j-1)L_{-1}^{j-1}w,
\]

and cancelling consecutive terms. It acts as the identity on \(\ker L_1\), and is self-adjoint for \(S\).

The universal \(G_2\) space has dimension \(\lfloor h/2\rfloor\) at every \(h\ge2\): one length-one PBW vector and \(\lfloor h/2\rfloor-1\) length-two vectors. It follows from the compatible \(\mathfrak{sl}_2\) decomposition that \(G_2\) has one quasiprimary at each even weight \(h\ge4\), none at odd weight, in addition to \(T\) at weight two. The vectors \(x_h\) span these lines. Equivalently, their nonzero norm polynomial below proves that they do not vanish in the universal module.

## Norm

Put

\[
a_h=\frac{2(4)_{h-4}^{\,2}}{(h-4)!(h+3)_{h-4}},
\qquad
r_h=\frac{288(h^2-h-1)}{(h-3)(h-2)(h-1)h(h+1)(h+2)}.
\]

Then

\[
S(x_h,x_h)=\frac{a_h}{4}\,c(c+r_h).
\]

Here is a derivation that also fixes the normalization. Write

\[
k_h(z)=z^h\,{}_2F_1(h,h;2h;z).
\]

The stress-tensor Ward identity gives

\[
z^4\langle T(\infty)T(1)T(z)T(0)\rangle
=\frac{c^2}{4}\left(1+z^4+\frac{z^4}{(1-z)^4}\right)
+2c\frac{z^2(1-z+z^2)}{(1-z)^2}.
\]

Since the weight-\(h\) coefficient of \(Y(T,z)T\) is \(C_h\), its quasiprimary coefficient is \(x_h\). Summing the \(\mathfrak{sl}_2\) descendants therefore gives

\[
z^4\langle T(\infty)T(1)T(z)T(0)\rangle
=\frac{c^2}{4}+2c\,k_2(z)
+\sum_{\substack{h\ge4\\h\text{ even}}}S(x_h,x_h)k_h(z).
\]

This identity can first be used at generic \(c\), where the relevant norms do not vanish, and then continued as a polynomial identity in \(c\).

The two elementary global-block expansions required to compare the expressions are

\[
z^4+\frac{z^4}{(1-z)^4}
=\sum_{\substack{h\ge4\\h\text{ even}}}a_hk_h(z),
\]

\[
\frac{z^2(1-z+z^2)}{(1-z)^2}
=k_2(z)+\sum_{\substack{h\ge4\\h\text{ even}}}b_hk_h(z),
\qquad
b_h=\frac{2(h^2-h-1)\Gamma(h)^2}{\Gamma(2h-1)}.
\]

For completeness, these expansions follow by finite coefficient extraction. If \(F(z)=\sum A_hk_h(z)\), then

\[
A_h=\operatorname{Res}_{z=0}z^{-2}k_{1-h}(z)F(z),
\qquad
k_{1-h}(z)=z^{1-h}\sum_{j=0}^{h-1}\alpha_jz^j,
\quad
\alpha_j=\frac{(1-h)_j^2}{j!(2-2h)_j}.
\]

The extraction identity is the orthogonality of solutions of the global Casimir operator \(z^2\partial_z((1-z)\partial_z)\), which is self-adjoint for this residue pairing. Distinct positive integer weights have distinct eigenvalues; the equal-weight residue is one.

For the first expansion, coefficient extraction gives

\[
a_h=\sum_j\alpha_j\binom{h-j-1}{3}+\alpha_{h-4}.
\]

The binomial sum is understood to vanish for \(h-j<4\). Chu–Vandermonde evaluates the sum as

\[
D_h=\frac{\Gamma(h)^2\Gamma(h+3)}{36\Gamma(h-3)\Gamma(2h-1)},
\]

whereas \(\alpha_{h-4}=(-1)^hD_h\). Thus the coefficient vanishes for odd \(h\), and equals \(2D_h=a_h\) for even \(h\).

For the second expansion, let \(F_h=\Gamma(h)^2/\Gamma(2h-1)\). Chu–Vandermonde and its first derivative give

\[
\sum_{j=0}^{h-1}\alpha_j=F_h,
\qquad
\sum_{j=0}^{h-1}j\alpha_j=-(h-1)^2F_h.
\]

The Taylor coefficient of the rational function at degree \(n\ge2\) is \(n-2+\delta_{n,2}\). Hence its weight-\(h\) block coefficient is

\[
\sum_{j=0}^{h-2}\alpha_j(h-j-2)+\alpha_{h-2}
=[1+(-1)^h](h^2-h-1)F_h.
\]

At \(h=2\) this is one; at odd \(h\) it vanishes; at even \(h\ge4\) it is \(b_h\). Finally, \(r_h=8b_h/a_h\), proving the norm formula.

## Sign and quotient

The constants \(a_h\) are positive. Put \(t=h(h-1)\ge12\). Then

\[
r_h=\frac{288(t-1)}{t(t-2)(t-6)}.
\]

Its logarithmic derivative is

\[
\frac1{t-1}-\frac1t-\frac1{t-2}-\frac1{t-6}<0.
\]

Thus \(0<r_h\le r_4=22/5\), with strict inequality when \(h>4\). At every \(c_q\le-22/5\), the \(T\) tower is negative, since \(S(T,T)=c_q/2<0\), and every length-two quasiprimary tower is positive except for \(q=5,h=4\), where its norm vanishes.

For \(q\ge7\), the universal restricted form on \(G_2\) is already nondegenerate. Its intersection with the full Shapovalov radical is therefore zero, so the result passes directly to the simple quotient.

For \(q=5\), the only restricted radical is the tower generated by

\[
x_4=L_{-2}^2\Omega-\frac35L_{-4}\Omega.
\]

This vector is singular at \(c=-22/5\): \(L_1x_4=0\), \(L_2x_4=(c+22/5)T=0\), and all higher positive modes annihilate it. Hence the entire tower lies in the full Shapovalov radical. Conversely, the intersection with that full radical is contained in the restricted radical, so there are no additional relations in \(G_2\). Dividing by this tower leaves the stated nondegenerate negative \(p=1\) layer and positive \(p=2\) layer.

The vacuum supplies the positive \(p=0\) layer. This completes the claim for \(p\le2\), all weights, and every odd \(q\ge5\).

## Remaining scope

This proof gives no sign control for orthogonal layers of degree \(p\ge3\). In particular, the scalar norm calculation above does not extend merely by knowing the total Kac determinant, because higher-length quasiprimary multiplicities grow and restricted-filtration determinants can vanish away from full-module null loci.
