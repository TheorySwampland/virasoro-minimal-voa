# Volterra density

Status: exact scalar-kernel identity for the remaining two-current map. Conversion to a uniform operator-norm bound on the hard-core quartic space remains in progress.

## Projective coordinate

The gradient defining Bochner coordinates is the stress-tensor one-point function divided by the central charge. For a coherent conformal transformation \(f\), the Ward identity gives \(\langle T\rangle=(c/12)S(f)\). Thus the Bochner coordinates are linear coordinates on the Schwarzian projective connection.

After inversion to a local coordinate, the Hill potential is

\[
Q(t)=\frac12S(f)(t)
=\frac12\sum_{n\ge2}(n^3-n)y_nt^{n-2}
=6\sum_{n\ge2}A_ny_nt^{n-2},
\qquad A_n=\frac{n^3-n}{12}.
\]

Let \(u''+Qu=0\), \(u(0)=0\), \(u'(0)=1\). The transformed current propagator with one endpoint at zero is \(u(w)^{-2}\); subtracting \(w^{-2}\) removes the vacuum contraction. Consequently the homogeneous degree-four coefficient of \(u^{-2}\) is the scalar functional controlling the two-current component of a quartic Bochner vector.

## Integral kernel

At \(w=1\), the Volterra equation reads

\[
u(t)=t-\int_0^t(t-s)Q(s)u(s)\,ds.
\]

Its ordered degree-\(p\) integral has density

\[
(-1)^p t_1(t_2-t_1)\cdots(t_p-t_{p-1})(1-t_p),
\qquad 0<t_1<\cdots<t_p<1.
\]

For the Brownian-bridge Green kernel

\[
G(t,s)=\min(t,s)\bigl(1-\max(t,s)\bigr),
\]

the determinant of \((G(t_i,t_j))\) on this ordered region is precisely the positive chain factor above. The Fredholm expansion therefore proves the formal identity

\[
u(1)=\det(I-GQ).
\]

It follows that

\[
u(1)^{-2}=\det(I-GQ)^{-2}.
\]

The homogeneous degree-\(p\) coefficient is

\[
\frac1{p!}\int_{[0,1]^p}
\operatorname{per}_2\bigl(G(t_i,t_j)\bigr)
\prod_{i=1}^pQ(t_i)\,dt_i,
\]

where

\[
\operatorname{per}_2(M)=\sum_{\sigma\in S_p}2^{\#\operatorname{cycles}(\sigma)}
\prod_iM_{i,\sigma(i)}.
\]

This follows directly by exponentiating \(-2\operatorname{Tr}\log(I-GQ)\) and grouping permutations by their cycles.

## Positive bound

The Green kernel is nonnegative and positive semidefinite. Hence

\[
0\le G(t_i,t_j)\le\sqrt{G(t_i,t_i)G(t_j,t_j)},
\]

and every permutation product is bounded by \(\prod_i t_i(1-t_i)\). Since \(\sum_{\sigma\in S_p}2^{\#\operatorname{cycles}(\sigma)}=(2)_p=(p+1)!\), the scalar density satisfies

\[
0\le\frac1{p!}\operatorname{per}_2(G(t_i,t_j))
\le(p+1)\prod_i t_i(1-t_i).
\]

At degree four, the right side is \(5\prod_i t_i(1-t_i)\). The hard-core input contributes a squared Vandermonde in the insertion variables; the estimate must still be combined with the quasiprimary projection and the correct discrete-series norm before it becomes an operator bound.

For conversion of conventions, the oscillator basis vector \(L_{-n}\Omega\) maps to

\[
\frac1{\sqrt2}\frac{(4)_{n-2}}{(n-2)!}x^{n-2}
\]

in the standard polynomial model of \(D_2\), where \(\|x^k\|^2=k!/(4)_k\). An insertion of \(Q(t)\) acts by \(3\sqrt2\) times evaluation in this polynomial normalization.
