# Parameter-seven even quartic target

**Status: this quartic target is resolved by the [parameter-seven theorem](../q7-even-sector/theorem.md), pending independent review.** Its all-weight argument combines the [odd recoupling theorem](../q7-recoupling/README.md), an analytic even tail from weight 68, and exact finite certificates. The channel analysis below records why the even case required an additional argument. Degree four is now complete for every allowed model parameter; the remaining research frontier is \(p\ge5\).

## Surviving channel

At total excitation \(N=h-8\), the degree-four symbol space for \(q=7\) is the symmetric translation-invariant polynomial space vanishing when three coordinates coincide. For odd \(N\), symmetry forces

\[
F(X,X,Y,Y)=0,
\]

and all products of disjoint lowest-pair projectors vanish. For even \(N\), this restriction may be a nonzero multiple of \((X-Y)^N\). Triple clustering does not exclude two distinct coincident pairs.

Consequently the double-pair channel survives after compression to the actual cluster quotient. The pair-image embedding also needs its cluster projection: the argument that made it automatically preserve triple clustering at odd degree used the now-missing spectator-diagonal zero. Importing either odd-degree simplification would be invalid.

## Completed continuation

The [even cluster compression](../q7-even-recoupling/README.md) splits off the kernel of \(F\mapsto F(X,X,Y,Y)\), whose complement has dimension at most one at each quasiprimary weight. Its even mixed-spin estimate controls the kernel, while exact endpoint moments describe the surviving line and its coupling. These component results preserve the actual cluster and line projections.

The [completed sector theorem](../q7-even-sector/theorem.md) supplies the additional control needed for the surviving channel. Its analytic tail covers every even weight at least 68; nineteen exact certificates cover weights 30 through 66, joined to the earlier weights 24, 26, and 28 and the original low-weight prefix. The quasiprimary expansion of the degree-two field's self-product remains a possible source of structural information, provided its prescribed-filtration projections are tracked.

The completion uses an analytic tail together with a finite prefix, so its scope is not inferred by extrapolating finite evidence. Existing completed proofs and certificates should not be rerun without a concrete need. The original goal still includes every filtration degree \(p\ge5\); the [degree-dependent negative-charge theorem](../uniform-degree/README.md) does not cover arbitrarily high degree at a fixed minimal-model charge.
