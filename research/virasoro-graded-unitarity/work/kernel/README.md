# Yang–Lee kernel route

Status: an explicit local positive disk integral is obtained for length two by translating the [length-two theorem](../form/length-two.md) and inverting its Casimir multiplier. Direct tensor-product Bergman and fixed-parameter Jack models are obstructed under the canonical coefficient identification. A scalar function of the global Casimir cannot extend the spectral model to length three. These statements do not disprove graded positivity and do not exclude general positive integral models. The new integral construction has a complete derivation below and remains subject to independent review.

## Canonical dual coordinate

Put `c=-22/5`. At weight `h`, take the FNO basis of the simple vacuum module, with parts at least two and adjacent parts differing by at least two. Order it by length. Write the Shapovalov block on lengths at most `p` as

\[
\begin{pmatrix} A&B\\B^t&D\end{pmatrix},\qquad C_p=D-B^tA^{-1}B,
\]

where `A` is the block of lengths less than `p`. For the calculations below this block is nondegenerate by the length-two theorem or by the displayed finite calculation. A functional on the length-`p` quotient has canonical polynomial

\[
f_\ell(z_1,\ldots,z_p)=
\sum_{n_1,\ldots,n_p\geq2}
\ell(L_{-n_1}\cdots L_{-n_p}\Omega)
z_1^{n_1-2}\cdots z_p^{n_p-2}.
\]

Only terms with total mode number `h` occur. Commutators shorten the word, so this polynomial is symmetric. The Yang–Lee null relation gives the familiar dual ideal

\[
f_\ell\in\Delta(z)^2\mathbb C[z_1,\ldots,z_p]^{\mathfrak S_p},
\qquad \Delta(z)=\prod_{i<j}(z_i-z_j).
\]

The corrected dual metric is `(-1)^p C_p^{-1}` in functional coordinates. In particular, the polynomial identification is fixed by coefficients; arbitrary degree-dependent coordinate changes are not allowed in the comparisons below. Such changes could manufacture a positive metric whenever positivity is already known and would not prove the conjecture.

The script [bergman.py](bergman.py) forms `C_p`, evaluates the polynomial of each projected FNO vector, and compares the corrected dual form with exact disk moments. It uses the shared exact Virasoro commutator engine [gram.py](../computation/gram.py).

## One-particle integral

Let

\[
(f,g)_{\mathrm B,p}=
\int_{\mathbb D^p}f(z)\overline{g(z)}
\prod_{i=1}^p(1-|z_i|^2)^2\frac{dA(z_i)}{\pi}.
\]

The elementary moment is

\[
\int_{\mathbb D}|z|^{2k}(1-|z|^2)^2\frac{dA(z)}\pi
=\frac{2}{(k+1)(k+2)(k+3)}.
\]

Since `S(L_{-k-2}Ω,L_{-k-2}Ω)=c(k+1)(k+2)(k+3)/12`, the corrected one-particle dual norm of `z^k` is

\[
\frac{30}{11(k+1)(k+2)(k+3)}.
\]

Thus the one-particle dual metric is exactly `(15/11)( , )_{B,1}`. A circle Jack/Selberg product has degree-independent one-variable monomial norms, so that particular circle model already fails at length one.

## Two-particle positive model

The product Bergman form carries the diagonal positive discrete-series action with one-particle lowest weight two. Let `\mathcal C` be the global `sl_2` Casimir, normalized to act by `h(h-1)` on a tower beginning at weight `h`. The ideal `Δ² Sym²` decomposes multiplicity-freely into towers beginning at even weights `h≥6`. Its lowest polynomial in the weight-`h` tower is

\[
f_h(z,w)=(z-w)^{h-4}.
\]

Write `d=h-4`. Vandermonde summation of the disk moments gives

\[
b_h=(f_h,f_h)_{\mathrm B,2}
=\frac{4d!(2d+6)!}{(d+6)!(d+3)!^2}.
\]

The [length-two theorem](../form/length-two.md) gives the norm of the quasiprimary projection of `L_{-(h-2)}L_{-2}Ω` as

\[
N_h=\frac{a_h}{4}c(c+r_h),\qquad
a_h=\frac{2(4)_{h-4}^2}{(h-4)!(h+3)_{h-4}},
\]

\[
r_h=\frac{288(h(h-1)-1)}{h(h-1)[h(h-1)-2][h(h-1)-6]}.
\]

The associated polynomial is `N_h f_h`, hence the dual norm of `f_h` is `1/N_h`. Since `a_h b_h=2/9`, the multiplier relative to Bergman is

\[
A_h=\frac{18}{c(c+r_h)}.
\]

Consequently the entire two-particle corrected dual metric is the explicit form

\[
\boxed{\quad (f,g)_{\mathrm{dual},2}
=(f,A(\mathcal C)g)_{\mathrm B,2},\qquad
A(t)=\frac{225}{242}
\left[1-\frac{720(t-1)}{11t(t-2)(t-6)}\right]^{-1}.\quad}
\]

This is a positive integral after application of the positive spectral multiplier, or equivalently

\[
(f,g)_{\mathrm{dual},2}
=(A(\mathcal C)^{1/2}f,A(\mathcal C)^{1/2}g)_{\mathrm B,2}.
\]

Positivity is immediate from `0<r_h≤r_6=29/70<22/5`, and the model is boundedly equivalent to the product Bergman form:

\[
\frac{225}{242}<A_h\leq\frac{350}{341}.
\]

The first scalar values are `A_6=350/341`, `A_8=4725/4961`, and `A_10=378/403`. Therefore the unmodified product Bergman form, even multiplied by one length-dependent scalar, fails at weight eight. In fact it fails even with a scalar depending on both length and weight, because weight eight contains two towers and the two relative eigenvalues there are distinct.

For example, on `f_0=(z-w)²(z²+w²)` and `f_1=(z-w)²zw`, the actual dual matrix and the product Bergman matrix are

\[
M=\begin{pmatrix}883/41943&-791/83886\\-791/83886&581/83886\end{pmatrix},\qquad
B=\begin{pmatrix}23/1050&-1/100\\-1/100&13/1800\end{pmatrix}.
\]

The eigenvalues of `B^{-1}M` are precisely `A_6,A_8`.

## Local positive density

The spectral model can be inverted explicitly. Put

\[
a=\frac{225}{242},\qquad s=\sqrt{\frac{104}{11}},\qquad
D(t)=(t-12)(t^2+4t-60/11),
\]

\[
\lambda_0=12,\quad\lambda_+=-2+s,\quad\lambda_-=-2-s,\qquad
b_j=\frac{4a}{D'(\lambda_j)},\quad
\nu_j=-\frac12+\sqrt{\lambda_j+\frac14}.
\]

The principal square root makes `ν_-` complex, but `P_{ν_-}` is real on `(1,∞)` because `P_ν=P_{-ν-1}`. Define

\[
\tau(z,w)=\left|\frac{z-w}{1-z\bar w}\right|^2,\qquad
x=\frac{1-\tau}{\tau},\qquad
K(x)=\frac1{x^2}\sum_{j\in\{0,+,-\}}b_jP_{\nu_j}(1+2x).
\]

Then the corrected two-particle dual metric has the local representation

\[
\boxed{\quad
(f,g)_{\mathrm{dual},2}
=\int_{\mathbb D^2}f(z,w)\overline{g(z,w)}K(x(z,w))
(1-|z|^2)^2(1-|w|^2)^2\frac{dA(z)dA(w)}{\pi^2}.
\quad}
\]

Here `K(x)>0` for `x>0`, `K(0)=a`, and `K(x)~20b_0x` at infinity. The apparent diagonal singularity is integrable on the `Δ²` ideal.

To verify the norm, write `f_h=(z-w)^{h-4}` and use the disk automorphism `z=(w+u)/(1+bar(w)u)`. Angular integration followed by a beta integral gives

\[
\|f_h\|_K^2
=\frac{2\Gamma(2h-1)}{\Gamma(h)^2}
\int_0^\infty x^2K(x)Q_{h-1}(1+2x)\,dx.
\]

For `C=h(h-1)` and `ν(ν+1)=λ`, integrating the Legendre equations by parts gives

\[
\int_0^\infty P_\nu(1+2x)Q_{h-1}(1+2x)\,dx
=\frac1{2(C-\lambda)}.
\]

The boundary term at infinity vanishes for the three degrees above and `h≥6`. Since

\[
\int_0^\infty x^2Q_{h-1}(1+2x)\,dx
=\frac2{C(C-2)(C-6)},\qquad
\sum_j\frac{b_j}{C-\lambda_j}=\frac{4a}{D(C)},
\]

the norm ratio is

\[
\frac{\|f_h\|_K^2}{\|f_h\|_{\mathrm B,2}^2}
=a\frac{C(C-2)(C-6)}{D(C)}=A(C).
\]

Both forms are invariant under the diagonal disk action, because `τ` is invariant. Equality on the multiplicity-free lowest vectors therefore proves equality on the entire ideal.

For positivity, use the hyperbolic continuation of the [Mehler–Dirichlet formula, DLMF 14.12.1](https://dlmf.nist.gov/14.12.E1):

\[
P_\nu(\cosh\eta)=\frac{\sqrt2}\pi
\int_0^\eta\frac{\cosh((\nu+1/2)t)}{\sqrt{\cosh\eta-\cosh t}}\,dt.
\]

The numerator of the linear combination in `K` has integrand

\[
g(t)=b_0\cosh(At)-|b_+|\cosh(Bt)+b_-\cos(Et),
\]

where `A=7/2`, `B²=s-7/4`, and `E²=s+7/4`. Partial-fraction identities imply `Σb_j=Σb_jλ_j=0`, so the constant and quadratic terms cancel. The remaining cosine term is nonnegative since `cos y-1+y²/2≥0`. The remaining hyperbolic terms are strictly positive for `t>0`, because `A>B` and `b_0A⁴>|b_+|B⁴`, and the same inequality then holds termwise in every higher even power. For an elementary exact bound, `3<s<4` gives

\[
b_0A^4=\frac{26411}{8208}a>3a,
\qquad |b_+|B^4<\frac{27}{80}a.
\]

Thus `g(t)>0` for `t>0`; the positive Mehler kernel proves `K(x)>0`. The expansion of `P_ν(1+2x)` at zero and the same partial-fraction identities give `K(0)=a`. The degree-three term `b_0P_3` controls its growth at infinity. More derivation and the fixed-Jack comparison are recorded in [the supporting note](jack/README.md).

## Fixed Jack parameter obstruction

The exact comparison in [the Jack note](jack/README.md) rules out orthogonality of the polynomials `Δ²P_λ^(α)` for any single ordinary Jack parameter `α`. In the standard monic convention, `P_(2)=m_(2)+2m_(1,1)/(α+1)`. Orthogonality in excess degree two forces `α=53/113`. The determinant-shift identity gives `P_(3,1)=m_(3,1)+2m_(2,2)/(α+1)`; excess degree four instead forces `α=2231/4667`.

This only excludes ordinary fixed-parameter Jack orthogonality under the canonical polynomial coordinates. It does not exclude transformed coordinates, a nonlocal operator inserted into a Jack integral, or a more general Selberg-type density.

## Three-particle multiplicity obstruction

At length three the ideal begins at weight twelve. Translation-invariant symmetric polynomials after removing `Δ²` are generated in degrees two and three. Thus the first two-dimensional space of lowest vectors occurs at weight eighteen. Set

\[
u=\sum_{i<j}(z_i-z_j)^2,\qquad
v=\prod_{i=1}^3(z_1+z_2+z_3-3z_i),
\]

and use lowest polynomials `Δ²u³, Δ²v²`. Both have global Casimir `18·17=306`. Exact Schur complementation gives the corrected dual matrix

\[
M=\frac1{113534458125}
\begin{pmatrix}
160627989248&43207235608\\
43207235608&1396962859043
\end{pmatrix},
\]

while the product Bergman matrix is

\[
B=\begin{pmatrix}
129435392/45147375&6721994/9029475\\
6721994/9029475&203910569/7223580
\end{pmatrix}.
\]

The two eigenvalues of `B^{-1}M` are

\[
\frac{90149678882676\pm504\sqrt{126147596014755823561}}
{194136354429875},
\]

approximately `0.435204321259024` and `0.493521049601274`. They are distinct and positive. Therefore no scalar function of the global Casimir can reproduce the length-three metric. Any analogous spectral construction must act nontrivially on multiplicity spaces, for example through additional operators commuting with the global conformal action. This is a finite exact obstruction, not a claim about the sign of higher layers.

## Free-field obstruction

Use the free-field normalization `[a_m,a_n]=mδ_{m,-n}` and

\[
L_n=\frac12\sum_m:a_ma_{n-m}:-Q(n+1)a_n,
\qquad Q=\frac3{2\sqrt5},\qquad c=1-12Q^2=-\frac{22}5.
\]

These conventions and the screening realization are recorded in Ridout–Wood, [*From Jack polynomials to minimal model spectra*, §2](https://arxiv.org/html/1409.4847v2), with `α_0=2Q`. The source realizes the minimal model as a subquotient and uses Jack pairings to evaluate screening operators; it does not identify those pairings with the filtered Shapovalov metric.

In the charge-zero Fock space, the ordinary positive oscillator metric has `a_n^*=a_{-n}`. Its adjoint relation is

\[
L_n^*=L_{-n}-2Qn a_{-n}\qquad(n\ne0),
\]

so it is not Virasoro-contravariant. Already

\[
T=\tfrac12a_{-1}^2+Qa_{-2},\qquad
\|T\|_{\mathrm{Fock}}^2=\tfrac75,\qquad S(T,T)=-\tfrac{11}5.
\]

More decisively, the Yang–Lee singular vector `χ=L_{-2}²Ω-(3/5)L_{-4}Ω` has nonzero Fock image

\[
\chi=\tfrac14a_{-1}^4+Qa_{-1}^2a_{-2}
+\tfrac25a_{-1}a_{-3}+\tfrac3{20}a_{-2}^2+\tfrac Q5a_{-4},
\]

with positive oscillator norm `504/125`, whereas its Shapovalov norm is zero. Thus restriction of the positive Fock metric does not descend through the minimal-model quotient. The calculation is reproduced by [free-field.py](free-field.py).

The usual charge-reflected pairing can restore Virasoro contravariance, but it is not the ordinary positive oscillator form. Consequently positivity of a screening or Jack integral alone cannot fill the missing identification. One must control the reflected form after removing all lower Virasoro-length components.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint --with sympy python research/virasoro-graded-unitarity/work/kernel/bergman.py
uv run --with sympy python research/virasoro-graded-unitarity/work/kernel/free-field.py
```

The output includes exact relative eigenvalues through length three and the explicit weight-eighteen primary matrices; saved output is in [bergman-output.txt](bergman-output.txt) and [free-field-output.txt](free-field-output.txt). The construction target left by this route is a positive operator or density on `Δ² Sym^p` whose multiplicity-space matrices are the actual Schur-complement dual metric. Unmodified product Bergman measure, ordinary fixed-parameter Jack orthogonality, and a scalar global-Casimir multiplier at length three do not supply it.

## Next test

A specific next candidate is the positive three-particle density

\[
W_3(z_1,z_2,z_3)=\kappa_3\prod_{i<j}K\!\left(
\frac{(1-|z_i|^2)(1-|z_j|^2)}{|z_i-z_j|^2}\right)
\]

against the product Bergman measure. Fix the one free normalization `κ_3` using the weight-twelve primary `Δ²`, then compare the new primary at weight fourteen and the full two-dimensional weight-eighteen matrix displayed above. The off-diagonal entry and two relative eigenvalues at weight eighteen are a concrete test that cannot be passed merely by matching one scalar Casimir norm. Failure of this pairwise product would motivate a genuine three-body invariant density; it would not refute graded positivity. No equality for `W_3` has been established in this batch.
