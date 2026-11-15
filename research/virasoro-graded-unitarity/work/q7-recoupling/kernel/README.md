# Transfer coefficient and rank one criterion

**Status: the requested uniform bound is proved, not independently reviewed.** The complete [five-eighteenths proof](sharp.md) combines exact Racah moments and a uniform resolvent tail with a finite rational prefix. It proves the mixed-spin estimate in [the pair reduction](../../odd-quartic-gap/pair/README.md) and supplies the missing odd-quasiprimary quartic estimate at \(q=7\). The coefficient formulas below are useful supplementary descriptions of the operator.

## Coefficient action

Put \(y=z-X\), \(u=w-X\), and write a degree-\(N\) translation-invariant polynomial as

\[
g(X,z,w)=\sum_{i=0}^N f_i y^i u^{N-i}.
\]

The hard-core symmetric odd space is exactly characterized by

\[
N\text{ odd},\quad f_i=f_{N-i},\quad
f_0=f_1=f_{N-1}=f_N=0,\quad\sum_i f_i=0.
\]

The endpoint conditions supply \(y^2u^2\); symmetry and the last condition supply \((y-u)^2\). Set

\[
b_r=\frac{(4)_r}{(8)_r}=\frac{840}{(r+4)(r+5)(r+6)(r+7)}.
\]

Expanding the beta integrals gives

\[
(K_zf)_r=(-1)^r b_r\sum_{i\le r}\binom{N-i}{r-i}f_i,
\]

\[
(K_wf)_r=(-1)^{N-r}b_{N-r}\sum_{i\ge r}\binom{i}{r}f_i.
\]

Indeed, the first substitution sends \((y,u)\) to \((-s y,u-s y)\), with \(s\) distributed as \(\operatorname{Beta}(4,4)\). The second is its variable-exchanged counterpart.

After setting \(f_i=\binom Ni h_i\), the sum simplifies, using oddness and symmetry, to

\[
((K_z+K_w)h)_r=(-1)^r\left[
b_r\sum_{i=0}^{r}\binom ri h_i
-b_{N-r}\sum_{i=0}^{N-r}\binom{N-r}{i}h_i\right].
\]

The constraints become \(h_i=h_{N-i}\), \(h_0=h_1=0\), and \(\sum_i\binom Ni h_i=0\). This supplies a rational coefficient formula at arbitrary degree without constructing a Virasoro Gram matrix.

## One adverse channel

Let \(e_j\) be the orthonormal channel basis coupling \(D_4\otimes D_2\) first, at fixed total excitation \(N\). The diagonal operator \(K_z\) has eigenvalue

\[
R_j=(-1)^j b_j.
\]

Let \(J\) be the unitary involution swapping the two \(D_2\) factors. Then \(K_w=JK_zJ\). Every vector \(v\) in the target space satisfies \(Jv=v\), and its second-order pair zero gives \(v_0=v_1=0\).

Put \(\lambda=5/18\). On these vectors the desired quadratic form is

\[
\langle v,(\lambda I-K_z-K_w)v\rangle
=-\lambda|v_2|^2+
\sum_{j=3}^{N}(\lambda-2R_j)|v_j|^2.
\]

All displayed coefficients for \(j\ge3\) are positive. For odd \(j\), \(R_j<0\); for even \(j\ge4\), \(R_j\le7/66<\lambda/2\). Thus only the \(j=2\) direction requires control.

The second row of \(Jv=v\) gives

\[
(1-J_{22})v_2=\sum_{j=3}^{N}J_{2j}v_j.
\]

Weighted Cauchy–Schwarz therefore proves the target bound if

\[
\boxed{\quad
\sum_{j=3}^{N}\frac{|J_{2j}|^2}{\lambda-2R_j}
\le\frac{|1-J_{22}|^2}{\lambda}.
\quad}
\]

The explicit diagonal Racah formula in [the proof](sharp.md) gives \(J_{22}<0\) for every relevant \(N\ge7\), so \(1-J_{22}>1\).

This is a sufficient condition, not an equivalence: it uses only one row of the symmetry constraint and discards the additional hard-core condition in the spectator pair. The exact moment and resolvent argument proves the strict inequality for every odd \(N\ge29\). The actual hard-core prefix at odd \(N=7,9,\ldots,27\) is positive by rational \(LDL^T\) certificates.

## Kernel attempt

A basis with positive symmetric remainder coefficients does not produce an entrywise-positive transfer matrix after division by the hard-core factor; already the first two-dimensional block has off-diagonal entries of opposite signs. Consequently a direct nonnegative-matrix row-sum argument in that basis is unavailable. This observation does not exclude a different positive kernel realization or a nontrivial similarity transform.
