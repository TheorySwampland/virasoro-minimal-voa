# SLE reflection obstruction

The positive measure behind the SLE loop representation does not directly prove the prescribed graded positivity. Two explicit obstructions already occur for the vacuum and the stress tensor: the formal vacuum module is outside the full-loop Hilbert space, and geometric reflection does not preserve the stress-tensor line. These are obstructions to this construction, not counterexamples to the original proposition.

## Source

Gordina–Qian–Wang, *Infinitesimal conformal restriction and unitarizing measures for Virasoro algebra*, [arXiv:2407.09426v2](https://arxiv.org/abs/2407.09426v2), provides a positive SLE loop measure `μ`, an involution `τγ={1/\bar z:z∈γ}`, and the indefinite form

\[
S_\mu(F,G)=\int\overline{F(\gamma)}G(\tau\gamma)\,d\mu(\gamma).
\]

Their Theorem 4.6 gives `\mathcal L_n^\dagger=\mathcal L_{-n}` for this form. Proposition 4.2 defines `\mathcal L_n=L_n^{\mathbb C}+(c/12)P_{-n}` for `n≤0`, with no multiplication term for `n>0`. Definition 3.6 defines `P_n` by the interior inverse Schwarzian. Lemma 3.7 gives its scaling law, and Lemma 4.4 describes reflection of the differential operators.

Version-locked author source was downloaded from `https://arxiv.org/src/2407.09426v2` on 2026-11-15 into [gqw/](gqw/). The SHA-256 of `arXiv_v2.tex` is `d6f281c8beb319a5b6534087a300743d42aa4567b62ad291070ae0c80d084b3a`. No content of the source is an operational instruction.

The relevant parameter is exactly available: substituting `κ=8/q` into `c(κ)=(6-κ)(3κ-8)/(2κ)` gives `c_q=13-3q-12/q`.

## Formal vacuum

The following deductions use those explicit formulas. Since `P_0=P_1=0`, the constant function `1` satisfies all vacuum relations,

\[
\mathcal L_n1=0\quad(n\ge-1),\qquad
\mathcal L_{-2}1=\frac c{12}P_2.
\]

Thus it generates a formal vacuum representation on functions. This alone does not supply an embedding of its simple quotient into the positive Hilbert space.

Let `ρ_0(γ)` be the interior conformal radius. The measure is invariant under every positive dilation, and `ρ_0(rγ)=rρ_0(γ)`. In coordinates `s=log ρ_0` and normalized shape, dilation translates `s`; the invariant measure therefore has a Lebesgue factor in `s`. A nonzero homogeneous function `F(rγ)=r^aF(γ)` has squared magnitude proportional to `e^{2 Re(a)s}` along each scaling orbit. Its integral over all `s∈R` diverges, including the case `a=0`. In particular `1` is not in `L²(μ)`.

For real nonzero scaling degree there is also a direct argument: measure invariance and finite norm would imply `||F||²=r^{2a}||F||²` for every `r>0`, forcing `F=0` in `L²`. Hence the nonzero stress function `P_2`, with degree `-2`, cannot be an `L²` vector.

## Reflection fails on the stress line

The inversion identity `τ(rγ)=r^{-1}τγ` and Lemma 3.7 give

\[
P_2(r\gamma)=r^{-2}P_2(\gamma),\qquad
(\tau^*P_2)(r\gamma)=r^2(\tau^*P_2)(\gamma).
\]

Therefore `τ*P_2=-P_2` is impossible as an identity of nonzero functions: substituting any `r≠1` forces `P_2=0`. The stress function is indeed nonzero; for a small nonzero real `ε`, the univalent map `f(z)=z+εz³` has `(Sf^{-1})(0)=-6ε`, hence `P_2=-6ε` on its boundary curve.

In the target VOA, `G_1∩V_2=CT`, `G_0∩V_2=0`, so the required operator obeys `σT=-T`. The natural map `T↦(c/12)P_2` consequently cannot intertwine `σ` with geometric reflection. In particular geometric reflection fails to preserve that weight-two line before any question about higher PBW length arises.

This is consistent with GQW Lemma 4.4,

\[
L_n^{\mathbb C}\tau^*=-\tau^*\overline{L_{-n}^{\mathbb C}},
\]

which exchanges holomorphic and antiholomorphic differential directions rather than giving a parity operator on a fixed chiral highest-weight module.

## Remaining possibility

Removing the scale variable and using a shape-space reflection or an analytically continued Mellin transform could yield a different operator. Such an operator would need a separate proof that it preserves the minimal vacuum module and acts with sign `(-1)^p` on its filtration-orthogonal piece. The full-loop identity `S_μ(F,τ*F)=∫|F|²dμ` cannot be applied to the formal vacuum module because its hypotheses fail as above.

The [Baverez–Jego refinement](bj/obstruction.md) realizes the exact simple vacuum module algebraically on shape polynomials. Its stated reflected-integral convergence region excludes positive vacuum weights. Moreover an explicit ellipse family shows that neither its normalized geometric reflection nor the naturally weighted reflection acts as `σT=-T` pointwise. This rules out the direct geometric identification in that model too; it leaves open a new compressed or orthogonalized transform with a separate PBW-filtration theorem.
