# Geometric form and filtration

**Status: a precise geometric reformulation and two obstruction results, not a positivity proof.** Equivariant intersection cohomology gives both the Virasoro contravariant form and a grading whose specialization induces the required PBW filtration. The unresolved step is a polarization theorem after the minimal-model radical is removed. Ordinary Hodge–Riemann positivity cannot be imported before that step.

## Geometric input

Braverman–Finkelberg–Nakajima, [*Instanton moduli spaces and W-algebras*, arXiv:1406.2381v5](https://arxiv.org/html/1406.2381v5), Theorem 1.4.1, realizes a generic Virasoro Verma module in localized equivariant intersection cohomology of the \(SL_2\) Uhlenbeck spaces. Its twisted Poincaré pairing is the Kac–Shapovalov form. Equations (6.4.4)–(6.4.5) give

\[
c=1+\frac{6(\varepsilon_1+\varepsilon_2)^2}{\varepsilon_1\varepsilon_2},
\qquad
h=\frac{(\varepsilon_1+\varepsilon_2)^2-a^2}{4\varepsilon_1\varepsilon_2}.
\tag{1}
\]

Their integral generator is \(\widetilde L_n=\varepsilon_1\varepsilon_2L_n\). It has cohomological degree four; equivariant parameters have degree two. Proposition 8.1.11 and Appendix B.2 identify the integral module's PBW generators with this grading. Section 6.8 defines the pairing using the longest-Weyl twist, which changes \(a\) to \(-a\). These are the source facts used below; they do not assert positivity at a minimal-model specialization.

## Exact specialization

For any allowed odd \(q\), choose

\[
(\varepsilon_1,\varepsilon_2,a)=(2,-q,2-q).
\tag{2}
\]

Direct substitution into (1) gives

\[
c=13-3q-\frac{12}{q}=c_q,
\qquad h=0.
\]

Thus the target is on an explicit integral one-parameter torus direction in the geometric parameter space. First impose the vacuum relation \(L_{-1}\Omega=0\), then divide by the remaining contravariant radical. Algebraically this yields the simple module in the problem. The generic geometric theorem alone does not replace these operations with an identified projective geometric object or a polarized summand.

The cohomological filtration does match the required algebraic filtration after these operations. To make the statement precise, begin with the free integral PBW lattice, take the span of homogeneous elements of cohomological degree at most \(4p\), specialize the parameters as in (2), and map to the simple vacuum quotient. A PBW word with \(r\) factors \(\widetilde L_{-n}\) has degree \(4r\). Polynomial coefficients in the equivariant parameters only increase this degree. Consequently every element of degree at most \(4p\) specializes to a word of length at most \(p\). Conversely every such word is the specialization of a degree-\(4r\) monomial because \(\varepsilon_1\varepsilon_2=-2q\ne0\). The image is exactly

\[
F^{\mathrm{coh}}_{4p}=G_pV_q.
\tag{3}
\]

This is an equality of filtrations defined by images; it makes no claim that taking a quotient commutes with an orthogonal splitting. It supplies the actual length filtration, rather than a filtration inferred only from a character.

## Why the generic Hodge argument fails

The source pairing is a localized, parameter-dependent twisted intersection pairing. Specializing a degree-two parameter to a nonzero real number mixes cohomological degrees. It does not preserve a pure Hodge decomposition. Moreover the two plane weights in (2) have opposite signs, and the longest-Weyl twist is part of the pairing. None of these data is the primitive polarization of a specified ample class on a projective variety.

A small exact calculation prevents an unqualified transfer of positivity from this geometric construction. The same specialization pattern with

\[
(\varepsilon_1,\varepsilon_2,a)=(3,-5,-2)
\]

gives the \((3,5)\) vacuum charge \(c=-3/5\). At weight four put

\[
v=L_{-2}^2\Omega-\frac35L_{-4}\Omega.
\]

The Virasoro commutator gives

\[
S(L_{-4}\Omega,L_{-4}\Omega)=5c,
\qquad S(v,L_{-4}\Omega)=0,
\qquad S(v,v)=\frac{c(5c+22)}{10}=-\frac{57}{50}<0.
\tag{4}
\]

Thus the new length-two layer is negative although the cohomological construction and filtration (3) still exist. The first additional vacuum singular vector of the \((3,5)\) model occurs at weight eight, so it does not remove this vector. This example is outside the research proposition; it only disproves the assertion that the general geometric realization and its cohomological filtration automatically imply the desired parity signs.

There is also no automatic parity match with ordinary Hodge–Riemann signs: increasing PBW length by one increases the integral cohomological degree by four. Any argument obtaining \((-1)^p\) must account for the twist and the specialized quotient, not simply use the parity of half the cohomological degree.

## Compactified Jacobian comparison

The [separate Jacobian note](jacobian/README.md) identifies a different exact geometric starting point: the compactified Jacobian of the cusp with exponents \((2,q-2)\) has the same cohomology algebra as the \(C_2\) algebra of \(V_q\). Classical freeness then identifies the associated length-graded VOA with the arc algebra of that finite geometric cohomology ring.

This promising algebraic match does not carry the contravariant form. For example \(\partial T=L_{-3}\Omega\) vanishes in the \(C_2\) quotient but has norm \(2c_q\ne0\). The finite Jacobian and the direct Hilbert-scheme family also have the wrong dimension growth for the full VOA. The missing construction is a chiral or arc lift with the actual metric and Virasoro action, rather than another positive metric on the finite ring.

## Remaining geometric target

A successful argument could use the integral Uhlenbeck lattice to construct, at (2), a geometric realization of the radical quotient whose polarized filtration is (3), and prove that its polarization equals the twisted form in the source. Alternatively it could lift the Jacobian cohomology algebra to its arc algebra while constructing the Virasoro contravariant form and a compatible polarization.

Either construction must determine the form on quasiprimary multiplicity spaces. A graded vector-space match, a positive auxiliary metric, or a total-signature identity is insufficient. The existing [canonical Cherednik mismatch](../cherednik/README.md) and [AFLT obstruction](../cherednik/aflt/README.md) remain compatible with these targets; no repeat of those calculations was needed here.
