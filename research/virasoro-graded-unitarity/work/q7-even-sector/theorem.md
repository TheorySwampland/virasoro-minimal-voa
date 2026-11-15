# All-weight parameter-seven positivity through degree four

**Status: complete argument with exact finite certificates, pending independent review.** At \(q=7\), the prescribed form has nondegenerate filtration restrictions and orthogonal-layer signs \((-1)^p\) for every conformal weight and \(0\le p\le4\). Together with the existing other-parameter theorems, this completes degree four for every model in the question. Higher filtration degrees remain outside this theorem.

## Statement and reduction

Let \(V_7=L(-68/7,0)\), with the filtration and two-point form in the research input. The [degree-three theorem](../degree-three/theorem.md) proves all lower layers. The [form comparison](../form/form-reduction.md) reduces the new claim to the Shapovalov quartic layer on quasiprimary spaces; the global decomposition respects the filtration and has positive descendant multipliers.

The [odd recoupling theorem](../q7-recoupling/README.md) already proves every odd quasiprimary case. It uses the true triple-cluster symbol quotient, a sharp mixed-spin bound, an analytic tail, and an exact finite prefix. The new issue is the surviving even double-pair channel, treated below.

## Even quasiprimary weight at least thirty

At even \(h\ge30\), let \(\mathcal C_h\) be the oscillator symbol complement of the true leading singular ideal. It consists of symmetric translation-invariant four-variable polynomials vanishing on a triple diagonal. Let

\[
\mathcal K_h=\{F\in\mathcal C_h:F(X,X,Y,Y)=0\}.
\]

The [exact cluster compression](../q7-even-recoupling/README.md) proves that \(\mathcal K_h\) has codimension one and that the quadratic-subtracted quartic form on it is bounded below by

\[
\mu I,\qquad \mu=\frac{2166882203}{155842050}>0,
\tag{1}
\]

in its positive oscillator norm. The proof uses \(\sum P_{ij}\preceq703I/450\) on this actual kernel and the combined-anchor Schur estimate. It does not extend an odd-parity simplification to even weights.

For the remaining line, use the actual \(Q_4Q_4\) OPE quasiprimary as a lift, where \(Q_4=:TT:-3\partial^2T/10\). Its top symbol projects to the canonical oscillator-orthogonal complement of \(\mathcal K_h\). The [exact rational four-point calculation](double-pair/README.md) proves that its norm after removing the quadratic layer exceeds \(2600\) times that projected symbol norm throughout this range.

The [mixed-functional identity](double-pair/mixed-functional.md) expresses its pairing with a kernel vector as three terms after quadratic subtraction. The dominant evaluation term vanishes identically on \(\mathcal K_h\). The remaining terms have the following bounds after normalization by the canonical line norm:

* The [pure four-variable permanent term](mixed-permanent.md) has squared functional norm less than \(5/4\).
* The [quadratic subtraction term](quadratic-functional.md) has squared functional norm less than \(0.012\). The norms of these two terms together sum to less than \(5/4\).
* The endpoint term has squared functional norm less than \(26000\), by the [nineteen-case exact prefix](endpoint-prefix.md) for \(30\le h\le66\) and the [analytic tail](endpoint-tail.md) for \(h\ge68\).

Thus the total mixed-block norm is less than \(164\), and its square is less than \(30000\). The normalized block on \(\mathcal K_h\) plus the chosen line is bounded below by

\[
\begin{pmatrix}\mu I&b\\b^*&D\end{pmatrix},
\qquad D>2600,\quad \|b\|^2<30000.
\]

More precisely its actual kernel block is at least \(\mu I\); hence its line Schur complement is larger than

\[
2600-\frac{30000}{\mu}>0.
\tag{2}
\]

This proves positivity of the whole quadratic-subtracted block. The actual \(Q_4Q_4\) lift and the Bochner kernel lifts are kept consistently throughout this estimate. Removing the remaining cubic layer adds a positive semidefinite form, since that layer is already proved negative definite in the simple quotient. Consequently the true quartic orthogonal layer is positive at every even \(h\ge30\).

## Finite remaining weight

The initial [full Gram certificate](../computation/certificate.json) covers \(q=7\) through weight 22, every filtration step, with the necessary comparison of restricted and full-column ranks. It handles genuine null vectors in the simple quotient rather than discarding arbitrary restricted null directions.

The only additional even quasiprimary weights below the new tail are 24, 26, and 28. The [focused exact calculation](../q7-even-finite/README.md) proves their quotient quartic Schur forms positive definite, with respective dimensions 9, 11, and 13. The unique universal quartic null direction at these weights is identified with the genuine triple-channel singular relation. Its saved certificate and exact matrices are sufficient for this finite prefix; no extrapolation to higher weight is made.

Every even quasiprimary weight is therefore covered. The already proved odd case, positive translation multipliers, and the filtered form comparison complete the statement for all full weight spaces and for the prescribed two-point form.

## Full degree-four scope

The result joins the [Lee–Yang theorem](../quartic/lee-yang-theorem.md), [parameter-nine theorem](../even-quartic/theorem.md), and [large-parameter theorem](../quartic/large-q/theorem.md). Hence for every odd \(q\ge5\), every conformal weight, and every \(p\le4\), the specified nondegeneracy and corrected positivity hold.

The original research goal still requires every higher filtration degree at each fixed \(q\). Neither this theorem nor the separate degree-dependent negative-charge region settles those quantifiers.
