# Exact pair comparison for every model

For every odd \(q\ge5\), the actual corrected length-two metric dominates the naturally rescaled colored-exterior reference at every weight. The difference is strictly positive on every surviving pair channel. This supplies the all-model base case for a possible higher-degree reference comparison; it does not prove that comparison at higher degree. The argument is pending independent review.

## Reference and scaling

Write

\[
q=2m+3,\qquad t=-c_q=3q-13+\frac{12}{q},
\qquad \alpha=\frac{t}{2m}=3-\frac4q.
\]

Let \(Q_{m,p}\) be the positive length-\(p\) metric of the [exact colored-exterior determinant reference](../cluster-resummation/exterior/README.md), with kernel \(\det(I+PP^*)^m\). Its length-one metric is \(2m\) times the stress oscillator metric, while the actual corrected metric is \(t\) times that metric. Therefore \(\alpha^p\) is the scaling which matches the leading independent-particle contribution in every degree.

On an even pair channel \(D_\ell\), put \(C=\ell(\ell-1)\), \(\ell\ge4\). The established pair and normal-map eigenvalues are

\[
r(C)=\frac{288(C-1)}{C(C-2)(C-6)},
\qquad
\eta(C)=\frac{144}{(C-2)(C-6)}.
\]

The actual corrected metric is

\[
\frac{H_{q,2}}{g_2}=t^2-tr(C).
\tag{1}
\]

At the integer Gaussian anchor \(c=-2m\), the full quadratic form is \(4m^2-2mr(C)\). Its nonlinear two-current component contributes \(-2m\eta(C)\); removing that component leaves the linear reference. Thus

\[
\frac{Q_{m,2}}{g_2}
=4m^2-2m\bigl(r(C)-\eta(C)\bigr)
=4m^2-\frac{288m}{C(C-6)}.
\tag{2}
\]

This also follows directly by taking the degree-two coefficient of the linear determinant. The reference vanishes only when \(m=1,C=12\), precisely the Lee–Yang leading quadratic relation; it is positive on every surviving channel.

## Positive difference

Subtracting the rescaled reference from (1) gives

\[
\begin{aligned}
\frac{H_{q,2}-\alpha^2Q_{m,2}}{g_2}
&=t\bigl[(\alpha-1)r(C)-\alpha\eta(C)\bigr]\\
&=\boxed{\frac{144t\bigl[(q-4)C-4(q-2)\bigr]}
{qC(C-2)(C-6)}}.
\end{aligned}
\tag{3}
\]

The denominator is positive for \(C\ge12\). At the lowest possible value, the bracket equals \(8(q-5)\), and it increases strictly with \(C\). Hence (3) is nonnegative for every allowed model and channel, with equality only at the common Lee–Yang null channel. Passing to the actual quotient proves

\[
\boxed{\qquad H_{q,2}\succ\alpha^2Q_{m,2}
\quad\text{on every nonzero length-two layer}.\qquad}
\]

The result holds on every translation descendant as well: both metrics are globally contravariant and the descendant multipliers are positive. The length-one comparison is equality by construction; the vacuum normalization also agrees.

Equivalently, on surviving channels the exact relative operator is

\[
\frac{H_{q,2}}{\alpha^2Q_{m,2}}
=1+\frac{144\bigl[(q-4)C-4(q-2)\bigr]}
{(3q-4)(C-2)\bigl[(q-3)C(C-6)-144\bigr]}.
\tag{4}
\]

For \(q=5\), cancelling the common null factor reduces (4) to

\[
1+\frac{72}{11(C-2)(C+6)},
\]

recovering the earlier all-weight Lee–Yang identity. For general \(q\), the correction in (4) tends to zero as \(C\to\infty\).

## Higher-degree target

The natural proposed inequality is

\[
H_{q,p}\succeq\left(3-\frac4q\right)^pQ_{(q-3)/2,p}
\]

on the genuine associated-graded quotient, with \(H_{q,p}\) obtained by the prescribed Shapovalov orthogonal projection. Formula (3) establishes it only through length two. The comparison would imply the desired sign at higher degree only after the lower filtration restrictions are known nondegenerate. A proof cannot replace that construction by an arbitrary positive quotient metric or ignore the nonlinear Gaussian features.
