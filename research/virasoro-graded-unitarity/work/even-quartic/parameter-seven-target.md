# Parameter-seven even quartic target

The odd quasiprimary case is settled by the [sharp recoupling theorem](../q7-recoupling/README.md). The even case has an additional channel that cannot be removed by the same parity argument. No even-weight positivity theorem is asserted here.

## Surviving channel

At total excitation \(N=h-8\), the degree-four symbol space for \(q=7\) is the symmetric translation-invariant polynomial space vanishing when three coordinates coincide. For odd \(N\), symmetry forces

\[
F(X,X,Y,Y)=0,
\]

and all products of disjoint lowest-pair projectors vanish. For even \(N\), this restriction may be a nonzero multiple of \((X-Y)^N\). Triple clustering does not exclude two distinct coincident pairs.

Consequently the double-pair channel survives after compression to the actual cluster quotient. The pair-image embedding also needs its cluster projection: the argument that made it automatically preserve triple clustering at odd degree used the now-missing spectator-diagonal zero. Importing either odd-degree simplification would be invalid.

## Concrete continuation

One possible reduction is to split off the kernel of the map \(F\mapsto F(X,X,Y,Y)\), whose complement has dimension at most one at each quasiprimary weight. The kernel again has vanishing disjoint-pair projections, but its even-degree mixed-spin recoupler still needs its own estimate. The surviving line and its coupling to that kernel require a separate Schur calculation.

The two-anchor proof has deliberately discarded positive quartic normal-normal contributions and the favorable cubic Schur subtraction. Retaining them may control precisely this surviving double-pair line. Another source of exact data is the quasiprimary expansion of the product of the degree-two field with itself: its global coefficients can be extracted from a rational stress-tensor correlation function, provided its prescribed-filtration projections are tracked.

These are targets for new arguments, not conclusions from the finite evidence. Existing completed proofs and certificates should not be rerun without a concrete need. Beyond this last quartic case, the original goal still includes every higher filtration degree; the [degree-dependent negative-charge theorem](../uniform-degree/README.md) does not cover arbitrarily high degree at a fixed minimal-model charge.
