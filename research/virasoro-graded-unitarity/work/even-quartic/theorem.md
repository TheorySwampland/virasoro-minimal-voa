# All-weight parameter-nine positivity through degree four

**Status: complete argument with exact finite certificates, pending independent review.** For \(q=9\), the prescribed filtration restrictions are nondegenerate with layer signs \((-1)^p\) at every conformal weight through degree four. This result does not cover higher filtration degree.

## Statement

Let \(V_9=L(-46/3,0)\), with the filtration and form in the research input. For every \(h\ge0\) and \(0\le p\le4\), \(B_h\) restricts nondegenerately to \(G_pV_9\cap V_{9,h}\), and its successive orthogonal layer has sign \((-1)^p\).

The [degree-three theorem](../degree-three/theorem.md) proves the lower layers. The [form reduction](../form/form-reduction.md) and positive global translation multipliers reduce the new claim to the quartic Shapovalov form on quasiprimary layers.

## Odd quasiprimary weight

The [combined-anchor proof](../odd-quartic-gap/exterior/analytic.md) applies at every odd quasiprimary weight. It retains the positive six-current sector at \(c=1\) together with the negative six-fermion sector at \(c=-2\). The effective negative coefficient is

\[
\gamma(t)=18+\frac{10}{t+1},\qquad t=-c.
\]

At odd quasiprimary weight, products of two disjoint lowest-pair projectors vanish. This gives \(\sum P_{ij}\preceq3I\), and at \(t=46/3\) the resulting normalized quartic margin is \(27088/5145>0\). There is no quadratic quasiprimary at odd weight. Eliminating the negative cubic layer improves the form, establishing every odd quasiprimary case.

## Even quasiprimary tail

The [even pair estimate](pair/README.md) proves

\[
\sum_{i<j}P_{ij}\preceq\left(3+\frac1{1000}\right)I
\qquad(h\ge28\text{ even}).
\]

It uses the exact recoupling operator, treats the nonzero double-pair channel, and bounds its tail by explicit rational and harmonic estimates. Its endpoint certificate is part of that note; the inequality is uniform beyond the endpoint.

The [combined quadratic Schur argument](schur.md) combines the two-current sectors of both anchors and retains their positive four-current sectors. The joint two-current coefficient is \(-t\), while the four-current operator is bounded below by \(t(t-2)I\). Orthogonality of the tangent and normal precursor sectors allows the quadratic minimization to be done without discarding this compensation.

Using the already proved raw bound \(R_4(h)<41/4\), the pair inequality gives the strict normalized quartic margin

\[
\frac{16962456097}{5611908750}>0.
\]

Removing the negative cubic layer can only improve it. This proves every even quasiprimary weight \(h\ge28\).

## Finite remaining weight

The original [full Gram certificate](../computation/certificate.json) includes \(q=9\) and every weight through twenty-two. It compares restricted ranks with the corresponding ranks against the full module, so its simple-quotient conclusions include the genuine weight-eight null direction.

Only even quasiprimary weights twenty-four and twenty-six remain between that prefix and the analytic tail. The new [finite certificate](finite/certificate.json), with [its exact construction](finite/README.md), gives:

| Weight | Quartic Schur dimension | Quartic inertia |
| --- | --- | --- |
| 24 | 10 | \((10,0,0)\) |
| 26 | 12 | \((12,0,0)\) |

The saved rational LDL pivots are strictly positive. The full universal quasiprimary restrictions at these two weights are nondegenerate, so their intersections with the full Shapovalov radical vanish. They therefore pass directly to the simple quotient. No assumption that an accidental restricted null vector vanishes in the quotient is made.

## Completion and scope

Every quasiprimary weight is now covered by the analytic odd argument, the analytic even tail, or the exact finite prefix. The global decomposition respects the filtration and has positive descendant norm multipliers. Thus the signs and nondegeneracy hold on every full weight space. The comparison with \(B_h\) completes the stated theorem.

Together with the all-weight quartic results for \(q=5\), odd \(q\ge11\), and the completed [parameter-seven theorem](../q7-even-sector/theorem.md), this establishes the prescribed proposition through degree four for every odd \(q\ge5\). These results await independent review. The full research goal still requires filtration degree \(p\ge5\) for every allowed \(q\).
