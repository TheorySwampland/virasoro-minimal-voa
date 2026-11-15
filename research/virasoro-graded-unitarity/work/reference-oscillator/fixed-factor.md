# A fixed exterior factor does not give a uniform frame

The colored-Vandermonde spanning argument is algebraically exact, but its simplest one-color subframe has singular values tending to zero with conformal weight. Fixing one exterior factor to its lowest Slater vector therefore cannot establish a weight-uniform lower comparison with the oscillator metric. This does not imply degeneration of the full exterior reference, which allows both exterior factors to vary.

## Multiplication subframe

The adjoint exterior map contains, up to the fixed length-dependent scalar in [ground.md](ground.md), the multiplication operator

\[
M_\Delta:\operatorname{Alt}(D_1^{\otimes p})
\longrightarrow
\Delta_p^2\operatorname{Sym}_p\subset D_2^{\otimes p},
\qquad f\longmapsto\Delta_p f.
\tag{1}
\]

The fixed first factor \(\Delta_p\) has \(D_1^{\otimes p}\) norm one. Every alternating polynomial is \(\Delta_p\) times a symmetric polynomial, so (1) is an algebraic bijection onto the cluster space, weight by weight.

For \(N\ge0\), choose the shifted Slater polynomial

\[
f_N(z)=\left(\prod_{i=1}^p z_i^N\right)\Delta_p(z).
\]

Its input norm is exactly

\[
\|f_N\|_{D_1^{\otimes p}}^2
=p!\prod_{j=0}^{p-1}\frac1{N+j+1}
=\frac{p!\,N!}{(N+p)!}.
\tag{2}
\]

Indeed the Slater determinant consists of \(p!\) mutually orthogonal monomials with one-particle degrees \(N,\ldots,N+p-1\).

Write the fixed finite polynomial

\[
\Delta_p(z)^2=\sum_\nu c_\nu z^\nu.
\]

The output norm is

\[
\|M_\Delta f_N\|_{D_2^{\otimes p}}^2
=
\sum_\nu|c_\nu|^2
\prod_{i=1}^p
\frac6{(N+\nu_i+1)(N+\nu_i+2)(N+\nu_i+3)}.
\tag{3}
\]

Every \(\nu_i\) lies between zero and \(2p-2\). Therefore, at fixed \(p\), the finite sum gives

\[
\|M_\Delta f_N\|^2
=6^pN^{-3p}\sum_\nu|c_\nu|^2
\left(1+O_p(N^{-1})\right).
\]

The same angular constant-term identity proved in [ground.md](ground.md) gives
\(\sum_\nu|c_\nu|^2=(2p)!/2^p\). Dividing by (2) yields the explicit asymptotic

\[
\boxed{\qquad
\frac{\|M_\Delta f_N\|^2}{\|f_N\|^2}
=\frac{3^p(2p)!}{p!}\,
N^{-2p}\left(1+O_p(N^{-1})\right).
\qquad}
\tag{4}
\]

In particular the ratio tends to zero for every fixed \(p\ge1\). The physical scalar \(2^pp!\) multiplying the squared adjoint map is independent of \(N\) and does not change this conclusion.

## Frame consequence

At each weight, \(M_\Delta\) is a square isomorphism between the alternating source and the clustered target. Equation (4) bounds its smallest squared singular value from above by a quantity tending to zero. The corresponding subframe operator \(M_\Delta M_\Delta^*\) therefore has no positive lower bound uniform in weight.

The full exterior map includes all pairs of Slater factors, not only \(\Delta_p\otimes f\). Their additional contributions may restore a uniform lower frame bound. Thus the obstruction isolates a specific invalid inference: algebraic spanning by \(\Delta_p^2s_\lambda\) does not by itself control the full reference metric quantitatively.
