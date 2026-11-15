# Total signature comparison

The total Shapovalov signature agrees with the signed FNO partition count for every odd model parameter \(q=5,7,\ldots,35\) and every conformal weight \(0\le h\le200\). This is a computational necessary-condition check, not a proof of filtration nondegeneracy or graded positivity. The implementation has not received independent review.

## Source

Adrian Kent, [*Signature Characters for the Virasoro Algebra*, arXiv:hep-th/9204081v2](https://arxiv.org/abs/hep-th/9204081v2), provides total signature formulas. The computation uses the wall-crossing equation (9), crossing sign (10), boundary condition (12), and the two averaging rules (15) and (16). It does not use the conjectural fermionic signature expression as an input.

Ralph M. Kaufmann, [*Pathspace Decompositions for the Virasoro Algebra and its Verma Modules*, arXiv:hep-th/9405041](https://arxiv.org/abs/hep-th/9405041), §4.2, states the conjectural signed FNO expression and reports comparison with Kent through order 100 for the \((2,5)\) and \((2,7)\) models. The present calculation extends the checked range. Search did not locate an all-weight identity proof; this is a bounded search result.

## Method

Write \(c(m)=1-6/[m(m+1)]\). The target \(c_q\) corresponds to \(m=2/(q-2)\). For generic \(m\), let \(S_m(x;n)\) denote the coefficient of weight \(n\) in the signature character with highest weight \(x\), and let \(P(n)\) be the ordinary partition number. Kent's recursion is

\[
S_m(x;n)=P(n)-2\sum_{rs\le n,\ h_{r,s}(m)>x}\epsilon(m,r,s)S_m(h_{r,s}(m)+rs;n-rs).
\]

The shift obeys \(h_{r,s}(m)+rs=h_{r,-s}(m)\), so all comparisons can be performed as exact comparisons of squared integer numerators when \(m=A/B\). The program uses \(m=2/(q-2)\pm1/M\), with \(M=10(q+N+1)^3\) for weight cutoff \(N\). These samples are on the appropriate side of every relevant rational boundary: the possible boundary denominators and numerator labels through weight \(N\) are bounded by the labels occurring in the recursion. No floating-point arithmetic is used.

At a generic central charge, the irreducible vacuum signature is the average of the limits from highest weights just above and just below zero, by (15). At the minimal-model central charge, (16) averages the limits of that vacuum quotient from the two central-charge sides. Thus the desired minimal-model coefficient is the average of four generic coefficients. Division by four is checked to be exact.

The independent combinatorial side enumerates multiplicities \(m_j\) for parts \(j\ge2\), with

\[
m_j+m_{j+1}\le(q-3)/2,
\qquad h=\sum_{j\ge2}jm_j,
\qquad \text{sign}=(-1)^{\sum_{j\ge2}m_j}.
\]

These are the vacuum FNO admissibility conditions. A dynamic program tracks the previous multiplicity and total weight. It computes the coefficient of the proposed signature directly from admissible partitions.

## Reproduction

```sh
uv run research/virasoro-graded-unitarity/work/algebraic/signature_compare.py --weight 200 --q 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 --output research/virasoro-graded-unitarity/work/algebraic/signature-comparison.json
```

The complete coefficient lists and per-model completion results are in [signature-comparison.json](signature-comparison.json). The process exited successfully. All 3216 coefficient comparisons agreed. For \(q=5\), the coefficients through weight 12 are

\[
(1,0,-1,-1,-1,-1,0,0,1,1,2,2,2).
\]

## Limitation

Even an all-weight proof of this total-signature identity would not establish the proposition by itself. Total inertia does not locate positive and negative directions relative to the fixed filtration. A nondegenerate indefinite space can have a degenerate restriction to a prescribed subspace, and distinct nondegenerate filtrations can distribute the same total inertia differently among their orthogonal layers. The additional statement required is definiteness of each layer with sign \((-1)^p\), together with existence of the nondegenerate layer splitting.
