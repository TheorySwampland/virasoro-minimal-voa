# Compatibility identity

Status: exact Riccati-defect and energy–Ward identities. A positive Sylvester certificate would prove compatibility, but the needed lower-data intertwiner has not been constructed. The energy commutator exposes an additional mixed defect rather than eliminating it.

## Riccati defect

Fix the lower-weight positive data, and stack the positive-half equations as \(Z^*H=B\). Let \(H_+>0\) solve

\[
H_+RH_+-kH_+-T=0,
\qquad R>0,\quad T\ge0,
\]

and define the Ward defect

\[
\mathcal D=Z^*H_+-B.
\]

Multiplication of the Riccati equation by \(Z^*\) gives the exact identity

\[
\boxed{\quad
\mathcal D(RH_+-kI)
=Z^*T+kB-BRH_+.
\quad}
\tag{1}
\]

No Ward compatibility is used in deriving (1). It identifies the precise lower-data covariance that would turn this into a positive Sylvester equation.

Suppose an operator \(\Lambda\), self-adjoint and nonnegative in a specified positive metric on the stacked equation space, could be constructed from the lower data such that

\[
BR=\Lambda Z^*,
\qquad
Z^*T=(\Lambda-kI)B.
\tag{2}
\]

Then (1) becomes

\[
\Lambda\mathcal D+\mathcal D(RH_+-kI)=0.
\]

Set \(X=R^{1/2}H_+R^{1/2}\) and \(\widetilde{\mathcal D}=\mathcal DR^{1/2}\). The equation is

\[
\Lambda\widetilde{\mathcal D}
+\widetilde{\mathcal D}(X-kI)=0.
\tag{3}
\]

Here

\[
X-kI=\frac{\sqrt{k^2I+4R^{1/2}TR^{1/2}}-kI}{2}\succeq0.
\]

If either \(\Lambda>0\) or \(T>0\), taking the Hilbert–Schmidt pairing of (3) with \(\widetilde{\mathcal D}\) forces \(\mathcal D=0\). The established half-Witt cyclicity makes \(T>0\) above a layer's first weight under the lower-weight positivity hypotheses. Thus a nonnegative \(\Lambda\) satisfying (2) would suffice there.

Equations (2) are a sufficient certificate, not identities established in this note. In particular, defining \(\Lambda\) by conjugating an already-known current metric would be circular; its positivity would merely restate the branch-selection problem. The generic positive-cone minimization argument does not provide (2).

## Compressed energy identity

The actual current metric is nondegenerate under the induction hypotheses and obeys both the Riccati and Ward equations, regardless of its still-unknown sign. Therefore the purely lower-data identity

\[
BRB^*-kBZ=Z^*TZ
\tag{4}
\]

holds. It is obtained by compressing \(HRH-kH-T=0\) with \(Z^*\) and \(Z\).

Equation (4) does not have a definite sign: it expresses \(kBZ\) as the difference of two positive Gram operators. Even when \(Z\) is surjective, proving \(BZ\succeq0\) still requires an additional inequality. Consequently (4) cannot be used as a positive Sylvester certificate without further structure.

## Energy–Ward commutator

The following calculation uses only the weight relation with \(L_0\), not full Virasoro closure. Define the positive and mixed defects by

\[
F_{nm}=[L_n,L_m]-(n-m)L_{n+m},\qquad n,m>0,
\]

\[
M_{nk}=[L_n,L_{-k}]-(n+k)L_{n-k}
-\frac c{12}(n^3-n)\delta_{nk}I,
\qquad n,k>0.
\]

At \(c=-22/5\), define the formal quadratic expressions

\[
Q_0=L_0^2+\frac15L_0+2\sum_{k>0}L_{-k}L_k,
\]

\[
Q_n=2\sum_{k>0}L_{-k}L_{n+k}
+\sum_{j=1}^{n-1}L_{n-j}L_j
+\left(2L_0+\frac{-3n^2+5n+2}{10}\right)L_n.
\]

For an actual Virasoro representation these are the modes of the weight-four null field. For a candidate metric they are simply the displayed operator expressions; their higher-mode vanishing must not be assumed before closure is proved.

A direct commutator expansion gives

\[
\boxed{\begin{aligned}
[L_n,Q_0]-3nQ_n
={}&2\sum_{k>0}M_{nk}L_k
+2\sum_{k>0}L_{-k}F_{nk}\\
&+\frac12\sum_{k=1}^{n-1}(2k-n)F_{n-k,k}.
\end{aligned}}
\tag{5}
\]

All sums are finite on a fixed-weight vector. To see the finite-sum term, after combining the negative-mode contributions the remaining positive-mode discrepancy is

\[
\sum_{k=1}^{n-1}(2k-n)L_{n-k}L_k
=\frac12\sum_{k=1}^{n-1}(2k-n)[L_{n-k},L_k].
\]

Its Virasoro part is \(-n(n-1)(n-2)L_n/6\). This cancels the remaining scalar terms exactly at \(c=-22/5\), leaving the last term of (5).

The Riccati construction, together with the classical creation identity and its adjoint, imposes \(Q_0=0\). But (5) then still contains both \(M_{nk}\) and the formal higher expression \(Q_n\); it does not isolate the positive-half defect \(F_{nk}\).

In an induction at weight \(h\), the term \(M_{nk}L_k\) is not automatically known merely because \(L_k\) first lowers the weight. Its commutator contains \(L_{-k}L_kw\), which returns to the new weight \(h\), where the current metric enters. Discarding it as a lower-weight relation would lose precisely the boundary contribution that a closure argument must control.

## Positive null-mode equation at a cutoff

Before full closure, imposing \(Q_n=0\) for \(n>0\) can add genuine compatibility conditions. At a fixed new weight \(h\), these conditions are affine-linear in the current metric. Indeed all negative factors in \(L_{-k}L_{n+k}\) end at weight \(h-n<h\), so they are already fixed by the lower data.

More explicitly, for a change \(\Delta\) of the current metric write

\[
\delta L_j=-H_{p-1,h-j}^{-1}E_j^*\Delta,
\]

with its inclusion into the appropriate lower-length space understood. Then

\[
\begin{aligned}
\delta Q_n={}&2\sum_{k>0}L_{-k}\,\delta L_{n+k}
+\sum_{j=1}^{n-1}L_{n-j}\,\delta L_j\\
&+\left(2(h-n)+\frac{-3n^2+5n+2}{10}\right)\delta L_n.
\end{aligned}
\tag{6}
\]

Every operator multiplying a variation on the left is lower-weight data. Thus (6) supplies an explicit additional linear system if one elects to impose the full positive null-field ideal during construction. No claim is made that its coefficient maps span, or that \(H_+\) satisfies it automatically. On a completed Virasoro representation its redundancy follows as usual; the distinction is the not-yet-closed candidate construction.

## Remaining target

The concrete possibilities isolated here are a lower-data positive intertwiner satisfying (2), a positive estimate controlling the additional terms in (5), or a construction satisfying the extra affine null-mode equations (6). None has been obtained. The cohomological spanning theorem supplies uniqueness of a compatible metric eventually at each length; it does not establish any of these compatibility mechanisms.
