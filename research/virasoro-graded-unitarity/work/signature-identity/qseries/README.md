# Signed Lee–Yang series

This note gives exact transformations of the signed FNO series at model parameter five, together with a concrete obstruction to a product-form identification. It does not prove equality with Kent's total signature, or any new filtration positivity statement. The deductions have not undergone independent review.

Write \(x\) for the conformal-weight variable, to distinguish it from the model parameter, and put \((x)_n=\prod_{j=1}^n(1-x^j)\). The signed FNO series is

\[
F(x)=\sum_{p\ge0}\frac{(-1)^p x^{p(p+1)}}{(x)_p}.
\tag{1}
\]

All identities below hold formally at \(x=0\); when analytic arguments are used, \(0<x<1\).

## Shift recurrence

For an integer \(a\ge1\), let \(F_a\) count partitions with parts at least \(a\), successive parts differing by at least two, and sign \((-1)^{\text{number of parts}}\). Subtracting the staircase \(a,a+2,\ldots,a+2p-2\) gives

\[
F_a(x)=\sum_{p\ge0}\frac{(-1)^p x^{p^2+(a-1)p}}{(x)_p},
\qquad F=F_2.
\tag{2}
\]

Separating partitions according to whether they contain \(a\) proves

\[
F_a=F_{a+1}-x^aF_{a+2},
\qquad F_a=1+O(x^a).
\tag{3}
\]

The boundary condition determines the entire family uniquely as formal series: truncating at any sufficiently large \(a\) fixes every prescribed coefficient. In particular,

\[
\frac{F_{a+1}}{F_a}
=\cfrac1{1-\cfrac{x^a}{1-\cfrac{x^{a+1}}{1-\cfrac{x^{a+2}}{\ddots}}}}.
\tag{4}
\]

Thus one possible proof of the Kent identity would be to organize its wall-crossing sums into a family obeying (3), with the indicated boundary condition. Matching only the first two members or finitely many coefficients is insufficient.

In standard notation \(A_x(z)=\sum_{p\ge0}x^{p^2}(-z)^p/(x)_p\) is Ramanujan's entire function, and \(F_a=A_x(x^{a-1})\). Direct coefficient subtraction gives \(A_x(z)=A_x(xz)-xzA_x(x^2z)\). The familiar Rogers–Ramanujan product evaluations use negative arguments of \(A_x\); they do not supply a product evaluation at the positive argument in (1).

## Bailey numerator

The partition-factor numerator admits the exact expansion

\[
\boxed{
(x)_\infty F(x)
=\sum_{n\ge0}(-1)^n x^{n(n+1)}(1-x^{2n+1})P_n(x)
}
\tag{5}
\]

where each \(P_n\) is the finite polynomial

\[
P_n(x)=\sum_{j=0}^n
x^{\binom{n-j}{2}}
\frac{(x)_{n+j}}{(x)_{n-j}(x)_j}.
\tag{6}
\]

The quotient in each summand is a polynomial, since it equals

\[
\begin{bmatrix}n+j\\j\end{bmatrix}_x
(x^{n-j+1};x)_j.
\]

For example, \(P_0=1\) and \(P_1=2-x^2\). Formula (5) replaces the unbounded chain length in a wall-crossing expansion by a single outer index and a finite polynomial target, although no chain resummation to this target is asserted here.

For the derivation, use a Bailey pair relative to \(a=x\), meaning

\[
\beta_n=\sum_{j=0}^n
\frac{\alpha_j}{(x)_{n-j}(x^2;x)_{n+j}}.
\]

Take \(\beta_n=(-1)^n/(x)_n\). The triangular Bailey inversion gives

\[
\alpha_n=\frac{(-1)^n(1-x^{2n+1})}{1-x}P_n(x).
\]

This is the direct specialization of [Lovejoy, *Bailey pairs and strange identities*, equation (3.7)](https://lovejoy.perso.math.cnrs.fr/Baileystrange.pdf). Apply the limiting Bailey identity

\[
\sum_{n\ge0}x^{n^2+n}\beta_n
=\frac1{(x^2;x)_\infty}
\sum_{n\ge0}x^{n^2+n}\alpha_n.
\]

For reference, this identity follows by applying the \(b,c\to\infty\) Bailey transform and then letting its finite index tend to infinity; the transform is stated in [Dousse–Lovejoy, Lemma 2.2](https://arxiv.org/abs/2509.21230). Since \((x^2;x)_\infty=(x)_\infty/(1-x)\), equation (5) follows. Every infinite rearrangement is also valid coefficientwise: its outer summands have valuation at least \(n(n+1)\).

## Jacobi determinant

On \(\ell^2(\mathbb Z_{\ge0})\), define the real symmetric Jacobi operator

\[
(J_x)_{n,n+1}=(J_x)_{n+1,n}=x^{(n+2)/2},
\qquad (J_x)_{n,n}=0.
\tag{7}
\]

It is trace class, because the sum of the absolute off-diagonal entries is finite. Then

\[
\boxed{F(x)=\det(I-J_x).}
\tag{8}
\]

To prove (8), first compress to the vertices \(0,\ldots,N\). A nonzero term in the determinant expansion is a product of disjoint adjacent transpositions: longer cycles cannot occur in a path graph. Selecting edge \(n\) contributes \(-x^{n+2}\), and adjacent edges cannot both be selected. Thus the finite determinant is the signed generating polynomial for parts in \(\{2,\ldots,N+1\}\) with gaps at least two. As \(N\to\infty\), these polynomials converge coefficientwise to (1), and the compressed operators converge in trace norm to \(J_x\). Continuity of the Fredholm determinant proves the analytic equality as well.

This is a specialization of the general connection between Jacobi characteristic functions and Ramanujan's function; see [Štampach–Šťovíček, *Factorization of the characteristic function of a Jacobi matrix*](https://arxiv.org/abs/1510.01454). The elementary determinant argument above fixes the normalization needed here.

## Product obstruction

The function \(F\) has infinitely many zeros in the real interval \((0,1)\), accumulating only at \(1\).

For a proof, let \(n_+(x)\) count eigenvalues of \(J_x\) strictly greater than one, with multiplicity. It is finite at each \(x<1\), since \(J_x\) is compact. When \(x\le1/4\), the maximum absolute row sum is at most \(x+x^{3/2}<1\), so \(n_+(x)=0\).

Fix any integer \(M\). Choose \(M\) disjoint blocks of three consecutive vertices, with at least one intervening unused vertex between blocks. At \(x=1\), the compressed path operator on each block has top eigenvalue \(\sqrt2>1\). Choose its normalized top vector in each block. The quadratic form on their \(M\)-dimensional span has no cross terms. The finitely many relevant edge weights tend to one as \(x\uparrow1\), so for \(x\) sufficiently close to one, the restriction of \(J_x-I\) to this span is positive definite. The min-max principle gives \(n_+(x)\ge M\).

Thus \(n_+(x)\) is unbounded near one. Norm continuity implies that this integer can change only when \(1\) is an eigenvalue, which by (8) is a zero of \(F\). Each compact \(J_x\) has a finite-dimensional eigenspace at one. Moreover, \(F\) is analytic and not identically zero, so its zeros are isolated inside \((0,1)\). Consequently there are infinitely many distinct zeros tending to one.

In particular, \(F\) cannot be a nonzero constant times a monomial times a finite product or quotient of factors

\[
(\varepsilon x^a;x^b)_\infty,
\qquad \varepsilon\in\{1,-1\},\quad a,b>0,
\]

with integer powers: each such factor is nonzero for \(0<x<1\). This excludes finite eta-quotients and the ordinary Rogers–Ramanujan product template. The cusp argument below excludes some modular sums as well. Arbitrary sums or differences of products, indefinite theta representations, and a resummation of Kent's chains into the determinant (8) remain possible unless they satisfy the additional modular hypothesis below.

These real zeros are cancellations in a signed generating function. They do not imply a null state, a failure of filtration nondegeneracy, or a counterexample to the research proposition.

## Modular obstruction

More generally, there is no identity

\[
F(e^{2\pi i\tau})=e^{2\pi i\beta\tau}f(\tau)
\tag{9}
\]

with constant \(\beta\), where \(f\not\equiv0\) is a scalar modular form or modular function for a finite-index subgroup of \(\mathrm{SL}_2(\mathbb Z)\), of fixed integral weight, meromorphic at the cusp \(0\). The same argument permits half-integral weight with a finite-order multiplier, using the usual chosen slash branch. Meromorphicity at that cusp is essential; the statement is not about arbitrary automorphic functions with an essential singularity there.

Indeed, let \(w>0\) be the cusp width and use \(S\tau=-1/\tau\). Meromorphicity means that the transformed function has a convergent Laurent expansion with a finite principal part,

\[
g(z)=z^{-k}f(-1/z)
=\sum_{n\ge n_0}a_n
\exp\left(\frac{2\pi i(n+\alpha)z}{w}\right),
\qquad a_{n_0}\ne0.
\tag{10}
\]

The rational shift \(\alpha\) accommodates the finite-order multiplier; without one it can be taken as zero. This is the standard cusp-expansion definition; see [Milne, *Modular Functions and Modular Forms*, §4](https://www.jmilne.org/math/CourseNotes/MF.pdf). A fixed nonzero slash normalization can be absorbed into the coefficients.

Setting \(z=i/y\), with \(y\downarrow0\), gives

\[
f(iy)=\left(\frac{i}{y}\right)^k
a_{n_0}\exp\left(-\frac{2\pi(n_0+\alpha)}{wy}\right)
\left(1+O\left(e^{-2\pi/(wy)}\right)\right).
\tag{11}
\]

Every displayed prefactor is nonzero. Thus \(f(iy)\) is nonzero for all sufficiently small positive \(y\), whether it vanishes or has a pole at the cusp. The monomial prefactor in (9) is also nonzero. This contradicts the infinite sequence of zeros of \(F(x)\) tending to \(x=1\), which corresponds to \(x=e^{-2\pi y}\) and \(y\downarrow0\).

Consequently, a proposed finite theta or product combination is excluded if it produces a nonzero scalar modular form of one weight, finite level, and meromorphic cusp behavior as above. The argument does not establish or exclude mock modularity, quantum modularity, a false or indefinite theta representation, a nonholomorphic modular completion, or an arbitrary sum lacking this cusp expansion. In particular, it is a restriction on possible formulas for the signed character, not a contradiction to the modularity of the ordinary unsigned minimal-model character.
