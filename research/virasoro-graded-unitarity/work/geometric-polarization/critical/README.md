# Critical stable-envelope obstruction

**Status: exact failure of a published theorem's hypothesis for the proposed rational torus, not a no-go theorem for every critical construction.** Adding the third ADHM loop makes the cubic potential invariant, but it does not make the torus action self-dual. The recent critical stable-envelope existence and dimensional-reduction results therefore do not supply the missing polarization in this presentation.

## The proposed critical presentation

Let \(V\) be the instanton vector space, \(W\cong\mathbb C^2\) the framing space, and \(G=\operatorname{GL}(V)\). Add a third loop to the ADHM representation space:

\[
R=\operatorname{End}(V)^{\oplus3}
\oplus\operatorname{Hom}(W,V)
\oplus\operatorname{Hom}(V,W),
\]

with coordinates \((B_1,B_2,B_3,I,J)\) and potential

\[
\mathsf w=\operatorname{Tr}\bigl(B_3([B_1,B_2]+IJ)\bigr).
\tag{1}
\]

Write \(s=2-q\). The rational torus relevant to the Virasoro specialization assigns loop weights

\[
\operatorname{wt}(B_1)=2,\qquad
\operatorname{wt}(B_2)=-q,\qquad
\operatorname{wt}(B_3)=q-2=-s.
\tag{2}
\]

The moment map \([B_1,B_2]+IJ\) has weight \(s\), including the usual framing action on \(I,J\). Thus (1) is invariant. This part of the proposed construction is valid.

## Required symmetry

Cao–Okounkov–Zhou–Zhou, [*Symmetric quiver varieties and critical stable envelopes*, arXiv:2601.02719v1](https://arxiv.org/html/2601.02719v1), Theorem 1.2/4.3 and Definition 2.3, require that the stable-envelope subtorus \(A\) make \(R\) self-dual as a \(G\times A\)-representation. The underlying quiver being symmetric and the potential being invariant are separate conditions.

The earlier [*Stable envelopes for critical loci*, arXiv:2512.23929v1](https://arxiv.org/html/2512.23929v1), Theorem 1.1 and Definition 4.1, has the same requirement. Its Remark 3.26 gives a failure example without self-duality. Example 6.13 places the stable-envelope torus in the factor excluding the symplectic-scaling torus when comparing tripled quivers with Nakajima varieties. The asymmetric-framing extension in Definition 9.19 and Theorem 9.20 changes only framing dimensions; it does not remove the loop symmetry condition.

## Character calculation

Let \(t\) denote the character of the proposed one-dimensional torus. The gauge-center-weight-zero part of \(R\) consists of the loops. Its torus character is

\[
\operatorname{ch}(R_{\rm loop})
=\operatorname{ch}(\operatorname{End}V)
\left(t^2+t^{-q}+t^{q-2}\right).
\]

Since \(\operatorname{End}V\) is self-dual, self-duality would require

\[
\{2,-q,q-2\}=\{-2,q,2-q\}
\tag{3}
\]

as multisets. For odd \(q\ge5\), the left side consists of three nonzero weights. An odd multiset invariant under negation must contain zero. Therefore (3) is false.

The obstruction cannot be cancelled by the framing summands: the central scalar in \(G\) has weights \(+1\) and \(-1\) on \(\operatorname{Hom}(W,V)\) and \(\operatorname{Hom}(V,W)\), whereas all loops have gauge-center weight zero. An equivariant self-duality must preserve this isotypic distinction. Subtracting the gauge Lie algebra to form the tangent class of the smooth quotient does not help either: that summand has torus weight zero and is itself self-dual.

Thus potential invariance imposes the sum relation

\[
2-q+(q-2)=0,
\]

whereas the existence theorem needs pairwise duality of characters. They are inequivalent conditions, and the proposed torus satisfies only the former.

## Quadratic stabilization

The failure survives the usual addition of equivariant nondegenerate quadratic variables. If \(E\) carries an invariant nondegenerate quadratic potential, its Hessian is an equivariant isomorphism \(E\cong E^\vee\). Consequently

\[
[R\oplus E]-[(R\oplus E)^\vee]
=[R]-[R^\vee]\ne0
\tag{4}
\]

in the representation ring of \(G\times A\). In particular, adjoining invariant pairs of opposite weights, as in ordinary quadratic or Knörrer stabilization, cannot repair the hypothesis. Altering an orientation line also does not change the character calculation.

This conclusion is deliberately limited to these stabilizations of the given presentation. A different derived presentation with additional constraints could change the relevant theorem or its hypotheses; none has been constructed here.

## Dimensional reduction and scope

Critical cohomology and dimensional reduction remain meaningful without this stable-envelope existence theorem. What fails is the proposed implication from an invariant cubic potential to a stable-envelope polarization for the rational direction (2). The compatibility theorem compares existing stable envelopes under its stated conditions; it does not manufacture the missing one after self-duality has failed.

One may instead use a framing subtorus satisfying the theorem and subsequently specialize residual equivariant parameters to \((2,-q)\). That is compatible with the established generic geometric framework, but leaves the same singular specialization and quotient-polarization problem. The cited results do not identify a Hermitian polarization of the specialized simple Virasoro quotient, and do not identify a sign involution with \((-1)^p\) on the prescribed PBW layers.

No new Virasoro sign theorem is claimed. This calculation closes a specific attempted bypass of the nonsymplectic rational-torus obstruction without changing the original research proposition.
