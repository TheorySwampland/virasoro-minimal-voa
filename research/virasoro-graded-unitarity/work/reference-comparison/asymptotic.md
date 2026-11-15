# First comparison coefficient

Status: an analytic all-degree identification of the first nontrivial comparison coefficient. It proves eventual comparison as $q\to\infty$ on each fixed finite weight block, but it does not give a weight-uniform threshold or prove the candidate at every minimal-model charge. The result remains subject to independent review.

## Actual metric

Work in the universal length-graded oscillator space $\operatorname{Sym}^pD_2$, with its positive form normalized to the identity. Put $c=-t$. The [coherent-kernel expansion](../triple-form/cumulant.md) identifies the first two diagonal coefficients as

$$
(-1)^pS_c|_{U_p}
=t^pI-t^{p-1}\mathcal R_p+O(t^{p-2}),
\qquad
\mathcal R_p=\sum_{i<j}r(\mathcal C_{ij}),
$$

where

$$
r(C)=\frac{288(C-1)}{C(C-2)(C-6)}.
$$

These coefficients survive the full lower-length Schur complementation. Indeed, for $p>s\ge2$, the mixed block $S(U_s,U_p)$ has polynomial degree at most $s-1$ in $c$. Every term of the exponential kernel has at most one factor per unit of left degree, and attaining $s$ factors would require only terms of left degree one. Bochner coordinates leave only $F_{11}$ among such terms, which would force equal left and right degrees. Thus the mixed degree is strictly smaller than $s$.

The Schur correction from a length-$s$ block consequently begins at degree at most $2(s-1)-s=s-2\le p-3$. Removing shorter blocks first does not increase this order. Cross terms with length one vanish exactly. Therefore the corrected primal metric satisfies

$$
H_p(t)=t^pI-t^{p-1}\mathcal R_p+O(t^{p-2}).
\tag{1}
$$

This argument is an exact formal power count. At any fixed weight the expansion is an ordinary matrix asymptotic as $t\to\infty$.

## Reference metric

The linear colored exterior reference has corrected kernel

$$
\det(I+P(y)P(w)^*)^m.
$$

The [exact two-particle calculation](pair.md) gives its first pair correction

$$
\zeta(C)=\frac{144}{C(C-6)}.
$$

Expanding the logarithmic determinant and polarizing its single quadratic connected term yields, at every degree,

$$
Q_{m,p}=(2m)^pI-(2m)^{p-1}\mathcal Z_p+O(m^{p-2}),
\qquad
\mathcal Z_p=\sum_{i<j}\zeta(\mathcal C_{ij}).
\tag{2}
$$

The other $p-2$ particles contribute only the tangent metric. The factorial normalization produces one copy of the correction for each unordered pair, exactly as in the actual cubic pair-operator derivation.

With $\alpha=t/(2m)$, subtracting the scaled reference in (2) from (1) gives

$$
H_p(t)-\alpha^pQ_{m,p}
=t^{p-1}\sum_{i<j}
\bigl[\alpha\zeta(\mathcal C_{ij})-r(\mathcal C_{ij})\bigr]
+O(t^{p-2}).
\tag{3}
$$

At the minimal-model parameters $q=2m+3$, $\alpha=3-4/q$, each pair coefficient is

$$
\alpha\zeta(C)-r(C)
=\frac{144\bigl[(q-4)C-4(q-2)\bigr]}
{qC(C-2)(C-6)}.
\tag{4}
$$

On symmetric pairs, $C=\ell(\ell-1)$ with even $\ell\ge4$, so $C\ge12$. The coefficient is nonnegative for every $q\ge5$. Equality occurs only at $q=5,C=12$. For that charge the corresponding pair-ground channel is precisely the one removed by the cluster relation. Thus the first correction has the desired sign in every degree. This is a statement about a coefficient, not a bound on the entire remainder in (3).

## Fixed-block consequence

For fixed $p$ and weight $h$, the associated-graded space stabilizes to the universal one when $m\ge p$, because its first defining cluster relation has length $m+1$. As $q\to\infty$, the leading pair coefficient in (3) tends to

$$
3\zeta(C)-r(C)
=\frac{144(C-4)}{C(C-2)(C-6)}>0.
$$

For $p\ge2$, its sum over pairs is positive definite on the nonzero fixed finite-dimensional symmetric weight space. The lower-order remainder is bounded there. Hence, for each fixed $(p,h)$, the proposed comparison is strictly positive for every sufficiently large odd $q$. Length one is an exact equality.

The threshold obtained this way may depend on $h$. Pair eigenvalues tend to zero as their conformal weight grows, so coefficient positivity alone supplies no uniform lower gap over the entire weight spectrum. Controlling the remainder relative to this decaying pair operator, while respecting the fixed-$q$ quotient, is the remaining structural problem.
