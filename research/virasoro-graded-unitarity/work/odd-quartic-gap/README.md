# Odd quartic comparison

**Status: analytic result, not independently reviewed.** The degree-four orthogonal quasiprimary layer has the required positive sign for \(q=9\) at every odd quasiprimary weight. This fills the \(q=9\) case left open in the earlier [odd-weight argument](../quartic/odd-weight.md). It does not address even quasiprimary weights at \(q=9\), and the corresponding \(q=7\) odd case remains open.

## Completed argument

The full proof is [the combined six-particle bound](exterior/analytic.md). Its two new ingredients are an odd-weight pair-projector estimate and a comparison that retains the positive six-boson sector of the \(c=1\) anchor.

For four symmetric stress particles at odd total quasiprimary weight, two disjoint lowest-pair projectors have zero product: their image would lie in \(\operatorname{Sym}^2D_4\), which has only even quasiprimary weights. The three disjoint matchings therefore give

\[
\sum_{i<j}P_{ij}\preceq3I,
\qquad
\mathcal R_4\preceq\frac{1011}{70}I,
\qquad
\sum_{i<j}\eta(C_{ij})\preceq\frac{549}{70}I.
\]

The six-particle precursor has two factors in the tangent space \(U=D_2\) and one in its orthogonal normal space. On this occupation sector, the sum of the three four-current symmetrizers has expectation at least \(1/3\). The all-channel input to this estimate is

\[
\tau_\ell=4-2r_\ell+2\eta_\ell
=4-\frac{288}{\ell(\ell-1)(\ell-3)(\ell+2)}\le4,
\qquad \ell=4,6,8,\ldots.
\]

It follows from the exact quadratic fermion-sector decomposition; it is not extrapolated from finite spectra. Schur decomposition of three symmetric current pairs, together with the retained bosonic sector, then replaces the coarse exterior constant \(24\) by

\[
\gamma(t)=18+\frac{10}{t+1}.
\]

At \(q=9\), \(t=-c_9=46/3\), the comparison margin is exactly

\[
6(t-2)\left(t+1-\frac{1011}{70}\right)
-\gamma(t)\frac{549}{70}
=\frac{27088}{5145}>0.
\]

Thus the raw quartic form is strictly positive on every odd quasiprimary symbol. The quadratic quasiprimary is absent there. Removing the negative cubic layer increases the form, and the previously established quotient argument gives the claimed positive orthogonal layer in the simple VOA. Descendants of these odd quasiprimaries inherit its sign.

## Remaining parameter seven

For \(q=7\), the symbol complement is the simultaneous kernel of all lowest triple projections. At odd weight, the triangle estimate and the vanishing of disjoint pair products give only

\[
\sum P_{ij}\preceq\frac{19}{9}I.
\]

The sharper bound \(\sum P_{ij}\preceq14I/9\) would suffice. It would give \(\mathcal R_4\preceq304I/35\) and \(\sum\eta\preceq164I/35\); at \(t=68/7\), the remaining comparison margin would be

\[
\frac{23004}{245}-\frac{284}{15}\frac{164}{35}
=\frac{19028}{3675}>0.
\]

That projector bound is not proved. The [pair reduction](pair/README.md) expresses it as a specific mixed-spin three-body inequality, with no remaining VOA normalization ambiguity. A favorable correction from eliminating the negative cubic block is another possible way to cover the gap, but no estimate using that correction was established in this batch.

The auxiliary [exterior spectrum](exterior/spectrum.md) investigates the Gaussian map itself and suggests stronger constants. Those finite spectra are kept separate from the analytic result and are not premises of the proof above.
