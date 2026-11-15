# Deformed Virasoro anchor feasibility

A deformed Virasoro family has an explicit endpoint with the desired sign per creation factor, but the available endpoint theorem does not preserve the minimal-model quotient. A second obstruction is that the usual deformed generators do not preserve the length filtration under positive modes. The Yang Lee nondegeneracy argument therefore does not directly extend along this family.

## Crystal form

Awata, Fujino, and Ohkubo, [arXiv:1512.08016v2, section 2.2](https://arxiv.org/html/1512.08016v2#S2.SS2), take the Hall–Littlewood limit \(q\to0\), retaining \(t\), with generators

\[
\widetilde T_n=(q/t)^{|n|/2}T_n.
\]

Their equation (2.21) gives the contravariant PBW matrix

\[
\widetilde B_{\lambda\mu}
=\frac{\delta_{\lambda\mu}}{b_\lambda(t^{-1})},
\qquad
b_\lambda(t^{-1})
=\prod_{r\ge1}\prod_{j=1}^{m_r(\lambda)}(1-t^{-j}).
\]

For \(0<t<1\), its sign is exactly \((-1)^{\ell(\lambda)}\). This is a direct sign calculation from their formula. However, the paragraph following that equation states that the endpoint has no singular vectors: the highest weights admitting singular vectors diverge in the limit. It is therefore an endpoint for a generic Verma space, not a flat endpoint of the vacuum minimal-model quotient.

## Minimal-model line

Lashkevich, Pugai, Shiraishi, and Tutiya, [arXiv:1911.11412v3, sections 2.1 and 3.3](https://arxiv.org/html/1911.11412v3), use

\[
q=x^{2\xi+2},\qquad t=x^{2\xi},\qquad
\xi=\frac{p}{Q-p}.
\]

For the \((2,Q)\) series this gives \(t=q^{2/Q}\). Their Felder cohomology constructs the corresponding irreducible representations. Along this line, \(x\to0\) sends both \(q,t\to0\), while the degenerate highest-weight parameters also vary. The fixed-\(t\), fixed-highest-weight crystal calculation above does not control this simultaneous limit. The paper proves fused-current identifications on Felder cohomology; it does not supply a positive particle-number form for this limit.

## Filtration obstruction

The defining commutator contains terms

\[
[T_n,T_m]=-\sum_{\ell\ge1}f_\ell
(T_{n-\ell}T_{m+\ell}-T_{m-\ell}T_{n+\ell})
\text{central term}.
\]

For example, with \(n=1,m=-3,\ell=2\), the first product is \(T_{-1}^2\). More generally a positive mode commuted through one creation factor can produce two negative modes. Thus ordinary current count need not be preserved, unlike the undeformed Virasoro length filtration. The inherited \(T_0\) action also need not be a scalar grading operator on a fixed energy space.

An anchor-and-continuity proof would need a flat minimal quotient, a deformation of the prescribed filtration, a compatible contravariant form, and a nondegeneracy argument for every filtration step. No such package was obtained in this bounded source check. The explicit crystal signs remain a useful indication of what an appropriate endpoint should recover.
