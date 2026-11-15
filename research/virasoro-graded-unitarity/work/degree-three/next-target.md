# Higher-degree pair bound

The pair-operator estimate used in the cubic proof extends to every particle number on the following explicit cluster sector. It does not control the higher connected cumulants.

## Pair bound

On the polynomial realization of $\operatorname{Sym}^pD_2$, the lowest-pair projector $P_{ij}$ has adjoint map given by restriction to $z_i=z_j$. A symmetric polynomial in its kernel vanishes to even order on that diagonal. Consequently

$$
\bigcap_{i<j}\ker P_{ij}
=\Delta(z)^2\mathbb C[z_1,\ldots,z_p]^{S_p},
\qquad \Delta(z)=\prod_{i<j}(z_i-z_j).
$$

This is the familiar Yang–Lee dual clustering sector. On it, the sum of pair correction operators obeys the all-degree quadratic-form bound

$$
\sum_{i<j}r(\mathcal C_{ij})\preceq
\binom p2\frac{29}{70}I.
$$

Thus the pair part remains controlled without a weight cutoff. Identifying the relevant orthogonal complement with this cluster sector at every higher length requires the corresponding associated-graded null relation; the standard Yang–Lee difference-two basis supplies the expected identification, but the bound itself only uses diagonal vanishing.

## Continuation

The [quartic target](../degree-four/target.md) records the exact next-layer expansion and its Schur-complement sign issue. No higher-degree positivity claim follows from the pair bound alone, and no additional cutoff scan was launched for this target.
