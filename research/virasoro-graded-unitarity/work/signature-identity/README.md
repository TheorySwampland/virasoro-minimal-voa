# Total-signature identity target

The all-weight identity between Kent's total signature and the signed FNO character remains unproved. This note gives an exact rational-charge recurrence for the former, while the [signed-series note](qseries/README.md) gives a shift recurrence, Bailey numerator, and Jacobi determinant for the latter at model parameter five. Their equality is an explicit resummation problem. No new filtration-positivity claim follows from these transformations, and the deductions await independent review.

## Rational threshold recurrence

Write \(Q\ge5\) for an odd model parameter, \(x\) for the conformal-weight variable, and

\[
m_0=\frac2{Q-2},\qquad
P(x)=\prod_{j\ge1}(1-x^j)^{-1}.
\]

For positive integers \(r,s\), put

\[
\alpha=Qr-2s,\qquad \beta=Qr+2s.
\]

The wall-crossing and averaging rules are Kent's equations (9), (10), (12), (15), and (16) in [*Signature Characters for the Virasoro Algebra*, hep-th/9204081v2](https://arxiv.org/pdf/hep-th/9204081). The following specialization replaces infinitesimal perturbations of \(m_0\) by integer comparisons and exact parity rules.

For \(\tau\in\{+,-\}\), let \(\epsilon_\tau(r,s)\) be the limit of Kent's crossing sign as \(m\to m_0\) from the indicated side. When \(\alpha\ne0\), it is

\[
\epsilon_\tau(r,s)=
\begin{cases}
(-1)^{\lfloor (Q-2)s/Q\rfloor-\mathbf1_{\tau=+,\ Q\mid s}},&\alpha>0,\\[2mm]
(-1)^{\lfloor (Q-2)r/2\rfloor+1-\mathbf1_{\tau=+,\ 2\mid r}},&\alpha<0.
\end{cases}
\tag{1}
\]

For \(a\ge1\), define two formal series by

\[
T_a^\tau(x)=1-2
\sum_{\substack{r,s\ge1\\
|Qr-2s|>a\ \text{or}\ Qr-2s=-\tau a}}
\epsilon_\tau(r,s)x^{rs}T_{Qr+2s}^\tau(x),
\tag{2}
\]

where \(+\) and \(-\) in \(-\tau a\) mean the numbers \(+1\) and \(-1\). Equation (2) determines the series uniquely, coefficient by coefficient: all summands have strictly positive \(x\)-degree, and only finitely many pairs satisfy \(rs\le n\) at any fixed coefficient \(x^n\). Also \(T_a^\tau\to1\) coefficientwise as \(a\to\infty\).

Then the exact vacuum signature at \(c_Q=13-3Q-12/Q\) is

\[
\boxed{
\operatorname{Sig}_Q(x)=\frac{P(x)}2
\left[
T_{Q-2}^+(x)-xT_{Q+2}^+(x)
+T_{Q-2}^-(x)+xT_{Q+2}^-(x)
\right].
}
\tag{3}
\]

This is an all-weight formula. It does not use the conjectural signed FNO series or an unproved positivity assumption. It is a reformulation of Kent's signature calculation, rather than a new theorem about the prescribed filtration.

## Threshold comparison

At \(m=m_0+\delta\), multiply the Kac numerator by \(Q-2\). A candidate wall has numerator

\[
\alpha+\delta(Q-2)(r-s).
\]

After crossing a wall with labels \((u,v)\), the shifted highest weight is \(h_{u,-v}(m)\), whose numerator is

\[
b+\delta(Q-2)(u+v),\qquad b=Qu+2v.
\]

The two squared numerators determine which wall is above that shifted weight. If \(|\alpha|\ne b\), the answer is simply \(|\alpha|>b\). In the equality case, integer arithmetic fixes the infinitesimal comparison without retaining \((u,v)\):

* If \(\alpha=b\), then \(r-u=2k\) and \(s+v=Qk\) for an integer \(k>0\). Hence \(r-s-u-v=-(Q-2)k<0\). This wall is above the threshold exactly on the \(\delta<0\) side.
* If \(\alpha=-b\), then \(r+u=2k\) and \(s-v=Qk\) for an integer \(k>0\). The derivative of its squared numerator minus the threshold's is positive, so it is above exactly on the \(\delta>0\) side.

Thus the recursion after any crossing depends only on \(b\), with precisely the endpoint rule in (2). The sign rule (1) follows because a floor function changes in the one-sided limit only when \(Q\mid s\), respectively \(2\mid r\). The boundary value at infinitely large highest weight is \(P(x)\), so dividing by \(P(x)\) gives (2).

For the vacuum, put \(a=Q-2\). The walls with \(\alpha=a\) have labels

\[
(r,s)=(1+2k,1+Qk),\qquad k\ge0,
\]

where \(k=0\) is the identically zero wall \(h_{1,1}=0\). The walls with \(\alpha=-a\) have labels

\[
(r,s)=(1+2k,Q-1+Qk),\qquad k\ge0.
\]

The nontrivial positive-numerator walls lie above zero on the \(\delta<0\) side, while the negative-numerator walls lie above zero on the \(\delta>0\) side. The \((1,1)\) crossing has sign \(+1\), degree one, and shifted threshold \(Q+2\). Averaging the highest-weight limits above and below zero therefore gives the generic vacuum quotients

\[
P(x)\bigl[T_a^+-xT_{Q+2}^+\bigr],\qquad
P(x)\bigl[T_a^-+xT_{Q+2}^-\bigr].
\]

Averaging these two central-charge limits gives (3).

## Interval form

Every summand in (2) is an interval with left endpoint \(a=|\alpha|\), right endpoint \(b=\beta>a\), and weight

\[
x^{rs}=x^{(b^2-a^2)/(8Q)}.
\]

For \(\alpha=+a\), its endpoints satisfy

\[
b\equiv a\pmod4,\qquad b\equiv-a\pmod{2Q};
\]

for \(\alpha=-a\), they satisfy

\[
b\equiv-a\pmod4,\qquad b\equiv a\pmod{2Q}.
\]

The positivity conditions \(r,s\ge1\) must also be retained. Iterating (2) produces ordered intervals: the next left endpoint exceeds the previous right endpoint, or equals it with the side's prescribed numerator orientation. Each interval contributes \(-2\epsilon_\tau\). For fixed left endpoint and orientation, shifting the right endpoint by \(4Q\) changes \((r,s)\) to \((r+2,s+Q)\) and reverses \(\epsilon_\tau\). This periodic structure is a possible route to a transfer recurrence or a determinant reduction. No such reduction to the FNO series has yet been proved.

## Precise remaining identity

For \(Q=5\), the signed FNO series is

\[
F(x)=\sum_{p\ge0}\frac{(-1)^p x^{p(p+1)}}{(x)_p}.
\]

The desired total-signature identity is exactly

\[
\frac12\left[T_3^+-xT_7^++T_3^-+xT_7^-\right]
=(x)_\infty F(x).
\tag{4}
\]

The [Bailey numerator formula](qseries/README.md) gives a single-index finite-polynomial expansion of the right side. The same note identifies \(F\) with a trace-class tridiagonal determinant and proves its shift recurrence. These are exact matching targets for the interval sum, not evidence that the resummation has already been achieved.

The determinant also proves that \(F\) has infinitely many real zeros in \((0,1)\). In particular, a finite eta-product or the usual Rogers–Ramanujan product template cannot be the missing identification. More generally, the leading Laurent term at cusp zero excludes a monomial multiple of any nonzero scalar finite-level modular form or function meromorphic at that cusp. Mock, quantum, false, or indefinite theta constructions remain outside this obstruction. These zeros express cancellations in a generating series and say nothing by themselves about null vectors or the validity of graded positivity.

The existing [finite comparison](../algebraic/signature-note.md) remains unchanged. No signature scan was repeated for this route. Even proving (4), or its general-\(Q\) analogue, would still leave the separate filtration-nondegeneracy and layer-sign questions.
