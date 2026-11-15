# Specialized geometric image and polarization

**Status: canonical radical-image construction and exact small fixed-locus results; no all-degree polarization theorem.** The minimal quotient can be isolated as the image of a specialized geometric pairing map. The remaining issue is a polarization compatible with its image filtration. Ordinary and critical stable-envelope theorems do not automatically provide it for the rational torus direction.

## Canonical image

Use the integral BFN lattices and twisted duality from the [geometric form note](../geometric-hodge/README.md). In the notation of [BFN, §8.1, equations (8.1.1)–(8.1.2)](https://arxiv.org/html/1406.2381v5), the compact-to-ordinary-support map is

\[
\iota_d:M_{A,d}(a)\longrightarrow D(M_{A,d}(-a)),
\tag{1}
\]

where the target is the dual lattice under their twisted Poincaré pairing. Both lattices are free at each instanton number. Work with \(\varepsilon_1\varepsilon_2\) inverted, and specialize to

\[
\chi_q:(\varepsilon_1,\varepsilon_2,a)=(2,-q,2-q).
\]

The specialization of the source is the ordinary Virasoro Verma module of highest weight zero at charge \(c_q\). Its two PBW realizations at \(a\) and \(-a\) are canonically identified by matching the highest vector and Virasoro words, since the highest weight depends only on \(a^2\). Relative to these bases, \(\iota_{d,q}\) is the Shapovalov Gram matrix. Consequently

\[
\ker\iota_{d,q}=\operatorname{Rad}S_{c_q,d},
\qquad
\operatorname{im}\iota_{d,q}\cong V_{q,d}.
\tag{2}
\]

The usual highest-weight argument identifies the contravariant radical with the maximal proper submodule. Thus (2) removes the vacuum null vector and every later null vector at once; it does not rely on recognizing individual fixed components as singular vectors.

Define the form on the image by

\[
S_{\mathrm{im}}(\iota v,\iota w)=S_{c_q}(v,w).
\tag{3}
\]

This is well-defined because changing a lift adds a radical vector. It is nondegenerate on the full image. With real PBW conjugation it is precisely the Hermitian form required before the two-point comparison. The previously proved integral-degree calculation gives the exact image filtration

\[
\iota_{d,q}(F^{\mathrm{coh}}_{4p}M_{q,d})=G_pV_{q,d}.
\tag{4}
\]

This closes a geometric identification gap: there is a canonical image carrying the actual module, form, and filtration. It does **not** prove that the restrictions in (4) are nondegenerate or that their orthogonal layers have the desired signs.

The order of operations matters. One takes the image **after** specialization. The image over the generic fraction field is the entire Verma module; specializing that already-localized image loses the new radical.

## Rational fixed locus

Put \(s=2-q\). In ADHM coordinates the rational cocharacter has plane weights \((2,-q)\) and effective framing weights \((0,s)\). The [fixed-locus calculation](fixed-locus/README.md) gives three concrete results.

* At instanton number one, the Uhlenbeck fixed locus is an affine line. On its nonzero smooth part the tangent weights are \((2,-q,s,0)\). Hyperbolic restriction of the intersection complex has shift \([2]\) in one direction and \([0]\) in the other, instead of the perverse shift \([1]\).
* At instanton number \(q-1\), an explicit graded ADHM component is another affine line. Its invariant coordinate is \(JB_1^{q-2}I\). Its nonzero points are regular framed bundles. The first possible dimension for this opposite-framing meson is exactly \(q-1\), matching the first nonvacuum singular-vector weight. The corresponding perverse displacement has magnitude \(q-2\).
* At instanton number two, the Gieseker fixed locus consists of two affine lines and three isolated points. The two affine lines have zero ordinary compact-to-ordinary cohomology image. All three points survive that map, but one has a nonzero perverse displacement.

The nonproper components may contribute to the radical, but their individual contributions to the BFN map must be identified before one can assert that they are exactly singular submodules. In particular, the assertion that the radical removes every nonperverse component is false on the full Gieseker space already at instanton number two.

## Degree-two discriminant

The three surviving Gieseker points have graded ADHM vector spaces

\[
V=\{s,s+2\},\qquad V=\{s,s-q\},\qquad V=\{0,s\}.
\]

Here braces list weights, each with multiplicity one. Their numbers of positive and negative tangent weights are respectively

\[
(n_+,n_-)=(4,4),\quad(4,4),\quad(3,5).
\tag{5}
\]

The last point has tangent weights

\[
-2,\ -q,\ -q,\ q,\ 2-2q,\ 2,\ 2,\ 4-q.
\tag{6}
\]

Every sign in (5) holds for all odd \(q\ge5\). The [symbolic character calculation](tangent.py), with [saved output](tangent.json), obtains them from the ADHM deformation complex, using weights affine in \(q\), not samples of model parameters.

Since the Gieseker space has complex dimension eight, the functor \(p_!j^*\) sends its normalized constant sheaf locally at these points to shifts \([0],[0],[2]\). Their ordinary localized intersection-form signs are \(+,+,-\), from the signs of their Euler classes. This matches the total signature of the simple vacuum module tensored with its diagonal Heisenberg factor at weight two. It does not yet identify any individual point with a Virasoro PBW vector: the Heisenberg removal and the longest-Weyl twist still have to be tracked.

The calculation suggests keeping nonzero **perverse displacement** as possible grading data. Requiring the entire surviving image to lie in perverse degree zero is stronger than what the desired graded sign could reasonably require. The displacement \([2]\) is compatible with an odd length sign, while the zero-displacement Heisenberg directions have positive sign. A general identification of displacement divided by two with the prescribed orthogonal length grading remains unproved.

The displacement can be isolated on the \(SL_2\) intersection-complex summand at this weight. Define

\[
I_\Phi(K)=\operatorname{im}\bigl(H_c^\bullet(X^\lambda,\Phi_\lambda K)
\longrightarrow H^\bullet(X^\lambda,\Phi_\lambda K)\bigr).
\]

The Gieseker–Uhlenbeck decomposition [BFN, Theorem 5.1.1](https://arxiv.org/html/1406.2381v5) is a direct sum with multiplicity one for each stratum. At instanton number two its summands besides \(\operatorname{IC}(\mathcal U_{SL_2}^2)\) are the finite pushforward of \(\operatorname{IC}(\mathcal U_{SL_2}^1)\boxtimes\mathbb Q_{\mathbb C^2}[2]\), and the two symmetric-product summands supported on \(S^2\mathbb C^2\) and \(\mathbb C^2\). Hyperbolic restriction commutes with the proper pushforward, and \(I_\Phi\) is additive on the resulting direct sum.

The first of these extra summands has zero image, because its degree-one factor gives \(\mathbb Q_{\mathbb A^1}[2]\) and the ordinary compact-to-ordinary map on \(\mathbb A^1\) is zero. Each symmetric-product summand gives one point in displacement zero: \(S^2\mathbb C^2\) is rationally smooth, its positive attractor is \(S^2\mathbb A^1\cong\mathbb A^2\), and the one-point symmetric-product stratum has a one-dimensional positive attractor. Subtracting these two zero-displacement contributions from the three surviving Gieseker points leaves

\[
I_\Phi\bigl(\operatorname{IC}(\mathcal U_{SL_2}^2)\bigr)
\cong\mathbb Q[2]
\tag{7}
\]

as a graded vector space, with Tate data omitted. In particular, concentrating this image in perverse degree zero is not the right target even after removing the Heisenberg summand. Equation (7) has exactly the displacement expected for the unique length-one stress state. It does not prove that the filtration from \(I_\Phi\) agrees at general weight with the specialized integral filtration (4), or identify a general polarization on that image.

## Stable-envelope boundary

The symplectic form has cocharacter weight \(s=2-q\ne0\). Therefore the rational cocharacter is not in the symplectic-preserving subtorus used by ordinary stable-envelope theory. The explicit shifts above show that this is a real geometric issue, not merely missing terminology.

Adding the third ADHM variable with weight \(q-2\) makes the potential

\[
\operatorname{Tr}\bigl(B_3([B_1,B_2]+IJ)\bigr)
\]

invariant. Nevertheless the recent critical stable-envelope theorems require a self-dual torus action on the representation, not just an invariant potential. The [critical-envelope note](critical/README.md) proves that the loop weights \(\{2,-q,q-2\}\) violate that hypothesis. Ordinary invariant quadratic stabilization does not repair it.

There is a legitimate symplectic intermediate action: restricting to \(\mu_{q-2}\) kills the symplectic character. Its ADHM fixed loci are cyclic-quiver varieties with two-dimensional framing at one vertex. The residual torus still scales the symplectic form, so this reduction alone gives no polarization theorem; the [fixed-locus note](fixed-locus/README.md) records the exact distinction.

## Remaining target

The image (2), with (3)–(4), is a precise object on which to seek a specialized polarization. One possible theorem would identify its PBW filtration with a filtration obtained from displaced perverse summands of rational hyperbolic restriction, and show that the twisted duality polarizes those summands with sign \((-1)^p\). The degree-two geometry gives a concrete test case. Another possibility is a new critical or cyclic-quiver construction whose actual hypotheses include the rational action.

Neither statement follows from purity or the decomposition theorem alone. The required identification concerns the filtration inside the image and the actual twisted form, not only the dimension or total signature of that image. No new all-degree positivity claim is made here.
