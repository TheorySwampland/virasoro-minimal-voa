# Signature resummation

The parameter-five Kent–FNO identity is still unproved. This continuation removes the nonlocal endpoint tails from Kent's recurrence, identifies an exact reflection symmetry between its two one-sided operators, and supplies an explicit boundary source. The direct shifted-wall family fails, and the remaining step is a vacuum-specific connection formula. No new graded-positivity theorem is claimed; the deductions await independent review.

## Exact reduction

The [endpoint transfer note](transfer/README.md) starts from the previously derived rational threshold functions \(T_a^\pm\). With

\[
q=x^{1/40},\qquad
V_a^\pm=\sum_{k\ge0}(-1)^kq^{(a+20k)^2}T_{a+20k}^\pm,
\]

their infinite endpoint sums become finite equations whose indices lie between \(a\) and \(a+21\). The two endpoint operators are squared affine-reflection factors in the interior, with different boundary rows at indices divisible by two or five. An explicit signed reflection about index ten intertwines the plus and minus equations.

This is a reduction to finite-band difference equations, not merely a reordering of the same infinite chain sum. It makes the potential folding test concrete. However, parity elimination still leaves five coupled residue components. The physical half-line solutions are selected by \(T_a^\pm\to1\), and an operator symmetry alone does not identify those solutions after reflection.

## Boundary source

The threshold recurrence has the exact extension

\[
\boxed{
T_0^+(x)=T_0^-(x)
=B(x):=\prod_{n\ge1}\frac{1-x^n}{1+x^n}.
}
\tag{1}
\]

To prove it, fix any real \(c<1\). Every real Kac weight is at least \((c-1)/24\), since the Kac numerator is a square. Therefore the full Verma form has no zero on the connected region \(h<(c-1)/24\), at any finite grade. Its signature there equals its \(h\to-\infty\) oscillator limit,

\[
\prod_{n\ge1}(1+x^n)^{-1}.
\]

In the Kent wall-crossing recurrence from large positive highest weight to this region, every wall is included. At the parameter-five charge, the nonzero-numerator walls give exactly the threshold-zero version of the previously established recurrence. The zero-numerator walls have labels

\[
(r,s)=(2k,5k),\qquad k\ge1.
\]

Their levels are \(10k^2\), shifted thresholds are \(20k\), and both one-sided crossing signs are \((-1)^k\). Indeed, on the plus side their numerator is negative and the floor in \(r/m\) approaches \(3k\) from below; on the minus side their numerator is positive and the floor in \(s/(m+1)\) approaches \(3k\) from above. Kent's two sign rules therefore agree. Dividing the displayed oscillator signature by \(P(x)=\prod(1-x^n)^{-1}\) proves (1).

Thus the Gaussian tail variables have the known connection source

\[
V_0^\pm+V_{20}^\pm=B(x).
\tag{2}
\]

Here \(T_0\) is the recurrence with every wall included. It is not being identified with the irreducible module at the degenerate minimum Kac weight itself; that point has additional quotient averaging. Confusing these two boundary objects would give a different problem.

The same argument works for every odd model parameter \(Q\): the zero-numerator walls are \((2k,Qk)\), their levels are \(2Qk^2\), and their signs are again \((-1)^k\). This source is therefore independent of \(Q\), even though the transfer operators depend on it.

## Target and failed extension

Let

\[
G(z)=(z;x)_\infty A_x(z),\qquad
A_x(z)=\sum_{p\ge0}\frac{x^{p^2}(-z)^p}{(x)_p}.
\]

The desired vacuum numerator is \(G(x)\), and the entire argument family obeys

\[
G(z)=(1-z)G(xz)
-xz(1-z)(1-xz)G(x^2z),\qquad G(0)=1.
\tag{3}
\]

The [Bailey transfer note](bailey/README.md) also proves an exact second-order recurrence for the finite numerator polynomials, with a full telescoping certificate. It supplies a second concrete way of recognizing a successful reduction.

The obvious proposal to realize (3) by the odd \((r,1)\) Kac-wall family is false. The [explicit obstruction](family-obstruction.md) gives

\[
[x^8]N_3(x)=2,
\qquad [x^8]G(x^3)=1.
\]

The extra contribution is the specified two-wall chain \((3,1)\to(5,1)\). Consequently one cannot obtain the vacuum identity merely by declaring that all shifted wall functions obey the \(q\)-Airy equation. This is a failure of the proposed auxiliary family, not a failure of the vacuum conjecture.

## Remaining step

The exact transfer, its reflection intertwiner, the source (2), and the asymptotic normalization are now available. What is missing is a connection or invariant reduction that sends the physical vacuum functional to the two-state equation (3). The [transfer note](transfer/README.md) rules out the literal fixed-parity fold explicitly: its transfer has a nonzero component in residue five, even when that boundary component is initially set to zero. The direct reflected physical solution also has the wrong leading Gaussian power. Thus both normalization and the weighted boundary coupling require a new transformation.

The retained calculation narrows the next question to that connection problem. No previously checked vacuum signature scan was repeated, and no equality is inferred from the existing finite agreement. Even a completed total-signature identity would remain separate from filtration nondegeneracy and the sign of each orthogonal layer.
