# Scalar projection transform

This note rewrites the alternating quasiprimary projection as an exact global-block and Jacobi transform. It identifies a sufficient positive-resolvent mechanism for all-weight monotonicity, but does not prove that mechanism for the cubic or quartic Volterra norm.

## Global block

Let $a_m$ be the unprojected squared extreme-functional norm in a fixed particle degree, and put $F(z)=\sum_m a_mz^m$. The projected scalar in the computation is

$$
\eta_h=\binom{2h-2}{h-2}
\sum_{j\ge0}\frac{(-1)^j\Gamma(2h-j-1)}{j!\Gamma(2h-1)}
\left(\frac{(h-2)!}{(h-j-2)!}\right)^2a_{h-j}.
$$

Terms below the minimum particle weight vanish. The summation coefficient is

$$
\frac{(2-h)_j^2}{j!(2-2h)_j}.
$$

Define the blocks

$$
g_h(z)=z^h\,{}_2F_1(h-1,h-1;2h;z).
$$

Then the triangular expansion of the same generating function is

$$
F(z)=\sum_h\frac{\eta_h}{\binom{2h-2}{h-2}}g_h(z).
$$

One way to prove the inversion is to use the Casimir operator

$$
\mathcal D=z^2(1-z)\partial_z^2+z^2\partial_z-z,
\qquad \mathcal Dg_h=h(h-1)g_h.
$$

It is self-adjoint for the residue pairing with weight $z^{-2}(1-z)^{-2}$. The dual solution is $z^{1-h}{}_2F_1(-h,-h;2-2h;z)$. Euler's transformation cancels the factor $(1-z)^{-2}$ and gives exactly the finite hypergeometric polynomial in the displayed projection formula. Orthogonality at unequal Casimir eigenvalues and the leading coefficient at equal weight establish the inversion.

In particular, applying a polynomial $P(\mathcal D)$ to $F$ multiplies the projected scalar at weight $h$ by $P(h(h-1))$. This permits differential identities for the unprojected kernel to be translated directly into recurrences or resolvent identities for the desired scalar.

## Jacobi form

Put $n=h-2$ and $C_h^{\rm bin}=\binom{2h-2}{h-2}$. Reversal of the terminating hypergeometric polynomial gives

$$
C_h^{\rm bin}z^{-n}{}_2F_1(-n,-n;-2n-2;z)
=P_n^{(2,0)}(2/z-1).
$$

Thus the binomial normalization removes every extra prefactor:

$$
\boxed{\displaystyle
\eta_h=\operatorname{Res}_{z=0}
z^{-3}P_{h-2}^{(2,0)}(2/z-1)F(z).}
$$

This is a formal-power-series identity and requires no analytic continuation.

If, in addition, $F$ has a suitable continuation to the slit plane with cut $[1,\infty)$ and grows sufficiently slowly that the large contour contributes zero, the same identity becomes

$$
\eta_h=\int_0^1 xP_{h-2}^{(2,0)}(2x-1)
\frac{\operatorname{Disc}F(1/x)}{2\pi i}\,dx.
$$

Here $\operatorname{Disc}F(t)=F(t+i0)-F(t-i0)$. Growth $F(z)=o(z^2)$ suffices for the large-contour term to vanish. More general growth requires retaining a subtraction or contour term; the cut formula cannot be assumed from the Taylor series alone.

Set

$$
J_n(x)=P_n^{(2,0)}(2x-1),\qquad
w(x)=(1-x)^2,\qquad
g(x)=\frac{x\operatorname{Disc}F(1/x)}{2\pi i(1-x)^2}.
$$

Then $\eta_h=\int_0^1w(x)g(x)J_{h-2}(x)\,dx$. The Jacobi operator and norm are

$$
\mathcal L=-\frac1{(1-x)^2}\frac{d}{dx}
\left[x(1-x)^3\frac{d}{dx}\right],
\qquad
\mathcal LJ_n=n(n+3)J_n,
\qquad
\int_0^1wJ_n^2\,dx=\frac1{2n+3}.
$$

Its eigenvalue is $\lambda_h=(h-2)(h+1)=h(h-1)-2$. Under sufficient regularity and vanishing boundary terms, repeated integration by parts transfers powers of $\mathcal L$ to $g$. Endpoint singularities must be retained explicitly; ignoring them could incorrectly remove logarithmic factors in large-weight asymptotics.

## Positive resolvent target

Since $J_n(0)=(-1)^n$, let $\Pi$ project onto the allowed even Jacobi degrees above the minimum particle weight. A spectral representation of the cut density of the form

$$
g=\Pi f(\mathcal L)\delta_0
$$

would give $\eta_h=f(\lambda_h)$ at the allowed even weights and zero at odd weights, with the endpoint distribution understood in the weighted pairing. If $f$ has a positive Laplace representation on the relevant spectral range, then the even-weight sequence is decreasing. The spectral projection is needed: the unprojected endpoint distribution has nonzero odd coefficients too. The finitely many low modes below the particle threshold must likewise be removed.

The known quadratic scalar illustrates the mechanism exactly:

$$
R_2(h)=\frac{288}{(C-6)(C-2)}
=\frac{288}{\lambda_h(\lambda_h-4)}
=72\int_0^\infty e^{-\lambda_hs}(e^{4s}-1)\,ds,
\qquad C=h(h-1).
$$

The integral has a positive integrand for $\lambda_h>4$, so monotonicity follows immediately. Finding an analogous positive resolvent or Laplace representation for the cubic and quartic scalar would settle their proposed monotonicity bounds. Pointwise positivity of $g(x)$ alone would not suffice, because the Jacobi polynomials oscillate.

## Volterra linearization

The coefficient recurrence can also be simplified before taking norms. Write $w=1+U$, $E=w^{-2}$, $\Theta=z\partial_z$, and $T(z)=\sum_{n\ge2}A_nx_nz^n$ with $A_n=(n^3-n)/12$. The stated recurrence for $U$ is equivalent to

$$
\Theta(\Theta+1)w=-6Tw.
$$

The reciprocal field $P=E^{-1}=w^2$ satisfies the linear third-order equation

$$
\Theta(\Theta+1)(\Theta+2)P
+24T(\Theta+1)P+12(\Theta T)P=0.
$$

This follows by setting $v=zw$, observing $v''+6Tz^{-2}v=0$, and using the symmetric-square equation for $v^2$. For a labelled set $I$ of modes with total weight $h$, it yields

$$
P_I=-\frac{12}{h(h+1)(h+2)}
\sum_{i\in I}A_{n_i}(2h-n_i+2)P_{I\setminus\{i\}}.
$$

The desired coefficients are then those of $E=P^{-1}$. At fixed particle degree all these coefficients are finite rational functions of the labelled mode indices, with integer-linear factors coming from subset sums. Squaring and summing at fixed total weight gives finite proper-hypergeometric multisums, and the Jacobi projection adds one terminating hypergeometric sum. This supplies a route to exact creative telescoping or harmonic-sum reduction. It is a structural closure statement, not a claimed recurrence certificate for the cubic or quartic sequence.
