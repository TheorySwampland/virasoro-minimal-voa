# Two-particle positive disk model

Status: a complete derivation of an explicit positive local disk integral for the Yang–Lee length-two Schur-complement dual metric, using the already established [length-two norm formula](../../form/length-two.md). This supplies a concrete integral realization, not a proof for filtration degree three or higher. The fixed-parameter Jack obstruction below is independently reproducible by [the script](check.py).

## Metric convention

Use the FNO dual identification of the length-two layer with

\[
\mathcal I_2=(z-w)^2\mathbb C[z,w]^{S_2}.
\]

The coefficient of \(z^{a-2}w^{b-2}\) is the value of the functional on the class of \(L_{-a}L_{-b}\Omega\). Let \(M\) be the dual of the induced Shapovalov Schur-complement form. Its sign is positive in degree two. Set

\[
B(f,g)=\int_{\mathbb D^2} f(z,w)\overline{g(z,w)}
(1-|z|^2)^2(1-|w|^2)^2\frac{dA(z)dA(w)}{\pi^2}.
\]

This convention uses the full ordered disk product, with no factor of \(1/2!\). Both forms are invariant for the diagonal global conformal action with weight two in each variable. The tensor product decomposes multiplicity freely into global conformal towers, with primary polynomials

\[
f_h(z,w)=(z-w)^{h-4},\qquad h=6,8,10,\ldots.
\]

Writing \(C=h(h-1)\), the length-two norm formula gives

\[
\frac{M(f_h,f_h)}{B(f_h,f_h)}
=A(C)
=\frac{225}{242}\,
\frac{C(C-2)(C-6)}{(C-12)(C^2+4C-60/11)}.
\tag{1}
\]

Equivalently this ratio is \(18/[c(c+r_h)]\), where \(c=-22/5\) and \(r_h\) is defined in the linked norm proof. For example the ratios at primary weight six and eight are respectively \(350/341\) and \(4725/4961\).

## Local integral

For two distinct disk points set

\[
\tau=\left|\frac{z-w}{1-z\overline w}\right|^2,
\qquad x=\frac{1-\tau}{\tau}
=\frac{(1-|z|^2)(1-|w|^2)}{|z-w|^2}.
\]

Put

\[
a=\frac{225}{242},\quad s=\sqrt{\frac{104}{11}},\quad
\lambda_0=12,\quad\lambda_+=-2+s,\quad\lambda_-=-2-s,
\]

\[
D(u)=(u-\lambda_0)(u-\lambda_+)(u-\lambda_-),\qquad
b_j=\frac{4a}{D'(\lambda_j)},\qquad
\nu_j=-\frac12+\sqrt{\lambda_j+\frac14}.
\]

For the negative square root argument take the square root with positive imaginary part. In particular \(\nu_0=3\), and \(P_{\nu_-}\) is the real conical Legendre function on \((1,\infty)\). Define

\[
K(x)=\frac{1}{x^2}\sum_{j\in\{0,+,-\}}b_jP_{\nu_j}(1+2x),\qquad x>0.
\tag{2}
\]

Then the claimed exact local realization is

\[
\boxed{\quad M(f,g)=\int_{\mathbb D^2} f(z,w)\overline{g(z,w)}
K\!\left(\frac{(1-|z|^2)(1-|w|^2)}{|z-w|^2}\right)
(1-|z|^2)^2(1-|w|^2)^2\frac{dA(z)dA(w)}{\pi^2}.\quad}
\tag{3}
\]

The weight is strictly positive. It extends to \(K(0)=a\), and as \(x\to\infty\) it grows like \(20b_0x\), where \(b_0=25/1254\). The Vandermonde square in \(f\) makes the diagonal singularity integrable. The disk boundary causes no additional divergence.

## Transform derivation

For a general invariant weight \(K(x)\), changing variables by the disk automorphism \(u=(z-w)/(1-z\overline w)\), integrating the angle of \(w\), and then its radius gives

\[
N_h[K]=\frac{1}{2h-1}\int_0^1
\tau^{h-4}(1-\tau)^2\,{}_2F_1(h,h;2h;\tau)
K\!\left(\frac{1-\tau}{\tau}\right)d\tau.
\tag{4}
\]

Here \(N_h[K]\) is the disk integral of \(|f_h|^2K\), with the normalization in (3). To see the inner radial integral explicitly, the change of variable gives

\[
\int_{\mathbb D}(1-|w|^2)^{2h-2}|1+u\overline w|^{-2h}\frac{dA(w)}\pi
=\frac{{}_2F_1(h,h;2h;|u|^2)}{2h-1}.
\]

The hypergeometric function \(\tau^h{}_2F_1(h,h;2h;\tau)\) is a positive constant multiple of \(Q_{h-1}(2/\tau-1)\). Substituting \(x=(1-\tau)/\tau\) in (4), the constants cancel in the ratio, giving

\[
\frac{N_h[K]}{N_h[1]}
=\frac{\displaystyle\int_0^\infty x^2K(x)Q_{h-1}(1+2x)\,dx}
{\displaystyle\int_0^\infty x^2Q_{h-1}(1+2x)\,dx}.
\tag{5}
\]

The two needed Legendre integrals are

\[
\int_0^\infty P_\nu(1+2x)Q_{h-1}(1+2x)\,dx
=\frac{1}{2[C-\nu(\nu+1)]},
\tag{6}
\]

\[
\int_0^\infty x^2Q_{h-1}(1+2x)\,dx
=\frac{2}{C(C-2)(C-6)}.
\tag{7}
\]

For (6), multiply the Legendre differential equations, subtract, and integrate the resulting Wronskian. At \(y=1\), \(P_\nu(y)\to1\) and \((y^2-1)Q_{h-1}'(y)\to-1\); the endpoint at infinity vanishes for the present parameters and \(h\ge6\). The change \(y=1+2x\) supplies the factor \(1/2\). Formula (7) follows from

\[
x^2=\frac16P_2(1+2x)-\frac12P_1(1+2x)+\frac13P_0(1+2x).
\]

Inserting (2) into (5), partial fractions give

\[
\int_0^\infty x^2K(x)Q_{h-1}(1+2x)\,dx
=\sum_j\frac{b_j}{2(C-\lambda_j)}=\frac{2a}{D(C)}.
\]

Combining with (7) proves (1) for the local model. Multiplicity freedom and diagonal global-conformal invariance then prove equality of the two forms on every tower and hence on all of \(\mathcal I_2\).

## Positive weight proof

Write

\[
\alpha=\frac72,\qquad \beta=\sqrt{s-\frac74},\qquad
\gamma=\sqrt{s+\frac74}.
\]

Thus \(b_0>0\), \(b_+<0\), \(b_->0\). Let

\[
g(t)=b_0\cosh(\alpha t)+b_+\cosh(\beta t)+b_-\cos(\gamma t).
\]

The divided-difference identities imply

\[
b_0+b_++b_-=0,\qquad
b_0\alpha^2+b_+\beta^2-b_-\gamma^2=0.
\]

Consequently

\[
\begin{aligned}
g(t)={}&b_0\left(\cosh(\alpha t)-1-\frac{\alpha^2t^2}{2}\right)
-|b_+|\left(\cosh(\beta t)-1-\frac{\beta^2t^2}{2}\right)\\
&+b_-\left(\cos(\gamma t)-1+\frac{\gamma^2t^2}{2}\right).
\end{aligned}
\]

The last term is nonnegative. Moreover \(3<s<31/10\), so

\[
\frac{|b_+|}{b_0}=\frac{14+s}{2s}<\frac{17}{6},\qquad
\beta^2<\frac{27}{20},\qquad
\frac{\alpha^4}{\beta^4}>\left(\frac{245}{27}\right)^2>\frac{17}{6}.
\]

Since \(\alpha>\beta>0\), comparison term by term in the two cosh series, beginning at degree four, proves that their displayed difference is strictly positive for \(t>0\). Hence \(g(t)>0\) for \(t>0\).

The Mehler–Dirichlet identity, continued from [DLMF 14.12.1](https://dlmf.nist.gov/14.12.E1) by \(\theta=ir\), is

\[
P_{-1/2+\kappa}(\cosh r)
=\frac{\sqrt2}{\pi}\int_0^r
\frac{\cosh(\kappa t)}{\sqrt{\cosh r-\cosh t}}\,dt.
\]

It applies to both real \(\kappa\) and imaginary \(\kappa\) here. Its positive kernel implies

\[
\sum_jb_jP_{\nu_j}(\cosh r)>0\qquad(r>0).
\]

This proves \(K(x)>0\). Finally the local series

\[
P_\nu(1+2x)=1+\lambda x+\frac{\lambda(\lambda-2)}4x^2+O(x^3)
\]

and the divided-difference identities give \(\sum_jb_jP_{\nu_j}(1+2x)=ax^2+O(x^3)\), proving the boundary value at zero.

## Selberg power test

For the simpler invariant power weight \(K(x)=x^u\), (4) reduces by Gauss summation to

\[
\frac{N_h[x^u]}{N_h[1]}
=\left(\frac{\Gamma(u+3)}2\right)^2
\frac{\Gamma(h-3-u)}{\Gamma(h-3)}
\frac{\Gamma(h+3)}{\Gamma(h+3+u)},
\qquad -3<\Re u<h-3.
\]

Indeed the \({}_3F_2(1)\) from the beta integral has a numerator and denominator parameter \(h\), which cancel. In particular the ratios for \(u=1,2\) are

\[
\frac9{C-12},\qquad\frac{144}{(C-12)(C-20)}.
\]

A single power cannot match (1), whose limit at large \(C\) is the nonzero constant \(a\). A constant plus a single power correction would require \(u=2\) from the \(C^{-2}\) asymptotic, but its rational poles fail to match (1). More generally an ordinary polynomial weight that is integrable already at \(h=6\) has degree at most two, and its transform has poles only at \(12,20\). Thus no such polynomial gives the required metric. The nonpolynomial weight (2) resolves this obstruction.

## Fixed Jack obstruction

The ordinary circular Jack metric already fails in one particle: the corrected dual norm of \(z^k\) is \(30/[11(k+1)(k+2)(k+3)]\), while the circular one-variable norm is constant in \(k\). The disk Bergman measure above has the required one-particle dependence.

Even after replacing the circle by a more flexible degree-dependent normalization, the two-particle Schur-dual metric does not orthogonalize \((z-w)^2P_\lambda^{(\eta)}\) for any single fixed Jack parameter \(\eta\). At polynomial degree two, in the basis \((z-w)^2m_2,(z-w)^2m_{11}\), its Gram matrix is

\[
\begin{pmatrix}883/41943&-791/83886\\-791/83886&581/83886\end{pmatrix}.
\]

Because \(P_2^{(\eta)}=m_2+2m_{11}/(\eta+1)\), orthogonality forces \(\eta=53/113\). At polynomial degree four, the matrix entries involving \((z-w)^2m_{31}\) and \((z-w)^2m_{22}\) are \(M_{31,22}=-4667/2097150\) and \(M_{22,22}=3449/2097150\). The determinant-shift identity \(P_{31}^{(\eta)}=m_{31}+2m_{22}/(\eta+1)\) then forces \(\eta=2231/4667\), a different value. This excludes a fixed Jack parameter even with an arbitrary scalar normalization at each total degree. These Jack conventions agree with the primary research exposition [Atai–Langmann, Eq. (5)](https://academic.oup.com/integrablesystems/article/5/1/xyaa001/5753949).

## Remaining direction

The local weight (2) was reconstructed from the known multiplicity-free two-particle spectral metric. In three or more particles, quasiprimary multiplicity appears, so a scalar function of the total Casimir cannot encode the complete metric. A product of pair weights, or a weight depending on all pairwise hyperbolic distances, is a concrete candidate to test. No equality or positivity argument for that higher-particle construction is established here.
