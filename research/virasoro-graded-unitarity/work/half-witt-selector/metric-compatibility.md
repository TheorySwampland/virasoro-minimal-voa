# Metric compatibility

Status: a variational characterization separates the positive Riccati branch from the positive-half linear constraints. It does not prove that the two constructions agree.

Fix lower-weight positive metrics, and let \(R>0\), \(T\ge0\), and \(k>0\) be the resulting Riccati data. On the cone of positive Hermitian matrices define

\[
\mathcal F(H)=\operatorname{Tr}(RH)-k\log\det H+\operatorname{Tr}(TH^{-1}).
\]

The first term is linear, the second is strictly convex, and the third is convex. The function tends to infinity on the boundary of the cone and as the norm tends to infinity. Its unique minimizer satisfies

\[
R-kH^{-1}-H^{-1}TH^{-1}=0,
\]

equivalently \(HRH-kH-T=0\). Thus the positive Riccati solution \(H_+\) is exactly this unconstrained minimizer.

The positive-half Ward conditions instead define the affine linear system

\[
Z_{nm}^*H=B_{nm}.
\]

Even when the \(Z\)-images span, uniqueness of a solution to this affine system does not imply that the unconstrained minimizer lies in it. One needs a compatibility identity, or a constructive positive solution satisfying both systems. Positivity of the minimizer and the correct dimension of the underlying FNO space supply neither assertion alone.

If the affine system has a positive feasible point, minimizing \(\mathcal F\) on its positive feasible set gives a constrained minimizer. Its stationarity equation can contain nonzero Lagrange multipliers. Proving those multipliers vanish would be one precise route to compatibility, but no such argument has been established here.

The [reference-energy comparison](../reference-energy/README.md) can bound the unconstrained minimizer from below if its reference subsolution inequality is proved. That comparison likewise does not remove the affine compatibility requirement.
