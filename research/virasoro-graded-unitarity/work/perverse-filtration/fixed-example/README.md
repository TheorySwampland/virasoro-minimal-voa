# Degree-four compact-image calculation

**Status: complete fixed-locus and graded-dimension calculation, pending independent review.** At every odd \(q\ge7\), the rational-torus compact image on the \(SL_2\) Uhlenbeck intersection-complex summand at degree four has one direction in displacement two and one in displacement four. At \(q=5\), only the displacement-two direction remains. These dimensions agree with the prescribed PBW layers at weight four. The calculation does not identify the corresponding subspaces or polarizations.

## Convention and geometric completeness

Use the [fixed-locus convention](../../geometric-polarization/fixed-locus/README.md): \(s=2-q\), effective framing weights \(0,s\), and

\[
B_1:V_n\to V_{n+2},\quad B_2:V_n\to V_{n-q},
\quad I:W_n\to V_n,\quad J:V_n\to W_{n+s}.
\tag{1}
\]

The two possible \(J\)-sources are \(V_0\) and \(V_{-s}\). Let \(\mathfrak M(2,d)\) be the smooth Gieseker space, of complex dimension \(4d\), and \(\mathcal U^d\) its Uhlenbeck affinization.

Every connected component of \(\mathfrak M(2,d)^\lambda\) contains a full-torus fixed point. Here is the needed argument, so that a list of monomial points is used to locate all components rather than substituted for the geometry. The scalar dilation \((B_1,B_2,I,J)\mapsto(tB_1,tB_2,I,t^2J)\) commutes with \(\lambda\) and contracts the affine Uhlenbeck space to its origin. Properness of the Gieseker–Uhlenbeck map gives a limit in the projective fiber over that origin. The \(\lambda\)-fixed connected component is preserved by the connected full torus and by this dilation; hence it meets that projective fiber. The torus action on the nonempty projective intersection has a fixed point.

Full-torus fixed points are indexed by bipartitions \((\alpha,\beta)\), with gauge weights

\[
\{2j-qi:(i,j)\in\alpha\}
\ \sqcup\
\{s+2j-qi:(i,j)\in\beta\}.
\tag{2}
\]

At degree four there are twenty such points. Their nineteen distinct \(\lambda\)-weight dimension vectors have multiplicities one at every vertex; precisely two monomial points share a dimension vector. Each corresponding scalar ADHM quotient is described below. Thus no positive-dimensional component is omitted merely because its monomial representative has zero tangent weights.

## Degree four

Write \(R_2=(2)\) and \(C_2=(1,1)\). The following table classifies the components for odd \(q\ge7\). A partition is written by its row lengths, so \(B_1\) moves along a row.

| Bipartition label or group | Number of components | Component |
| --- | ---: | --- |
| \(((4),\varnothing),((3,1),\varnothing),((2,1,1),\varnothing),((1,1,1,1),\varnothing)\) | 4 | \(\mathbb A^1\) |
| \(((2,2),\varnothing)\) together with \(((2,1),(1))\) | 1 | \(\mathbb P^1\times\mathbb A^1\) |
| \(((3),(1)),((1,1,1),(1))\) | 2 | \(\mathbb A^1\) |
| \((R_2,C_2),(C_2,R_2)\) | 2 | \(\mathbb A^1\) |
| \((R_2,R_2),(C_2,C_2)\) | 2 | Point |
| \(((1),\beta)\), \(|\beta|=3\) | 3 | Point |
| \((\varnothing,\beta)\), \(|\beta|=4\) | 5 | Point |

Consequently

\[
\mathfrak M(2,4)^\lambda
\cong8\mathbb A^1\ \sqcup\
(\mathbb P^1\times\mathbb A^1)\ \sqcup\ 10\{\mathrm{pt}\}
\qquad(q\ge7\text{ odd}).
\tag{3}
\]

These component descriptions come from the scalar equations, as follows.

### Projective-times-affine component

The shared dimension vector is \(V=\{0,2,-q,s\}\). Stability forces \(I_0\), \(B_1:V_0\to V_2\), and \(B_2:V_0\to V_{-q}\) to be nonzero. Normalize them to one. Write \(c\) for \(B_2:V_2\to V_s\), \(d\) for \(B_1:V_{-q}\to V_s\), \(y\) for \(I_s\), and \(z\) for \(J:V_0\to W_s\). The only moment equation and remaining stability condition are

\[
d-c+yz=0,\qquad(c,y)\ne(0,0).
\]

The remaining gauge group scales \(c,d,y\) simultaneously and leaves \(z\) fixed. Eliminate \(d=c-yz\). The quotient is

\[
\bigl((\mathbb A^2_{c,y}\setminus\{0\})\times\mathbb A^1_z\bigr)/\mathbb G_m
\cong\mathbb P^1_{[c:y]}\times\mathbb A^1_z.
\tag{4}
\]

In particular the affine direction is a **trivial** factor, not a potentially nontrivial line bundle whose Euler class might contribute to the compact image.

### Affine-line component

For the four nonsquare first-framing diagrams of size four, all diagram arrows are normalized to one. No \(I_s\) is present, so \(J:V_0\to W_s\) is a free scalar and does not enter \(IJ\). This gives four affine lines.

For the first-framing straight row or column of size three together with the second framing, the cross arrow into \(V_s\) equals \(\pm yz\) by the moment relation. Stability forces \(y=I_s\ne0\); normalize it to one. Then \(z=J_0\) is free. This gives the next two affine lines.

For opposite two-box orientations, for example \(V=\{0,2,s,s-q\}\), normalize the two chain arrows and \(I_0\). The cross arrow \(V_2\to V_s\) again equals \(yz\), and stability forces \(y\ne0\). Thus \(z\) is the sole free parameter. The other mixed orientation is identical up to the sign in the moment equation.

### Isolated component

For equal two-box orientations, the additional moment equation along the continuation of the second chain forces the cross arrow into \(V_s\) to vanish. Stability then forces \(I_s\ne0\), and the remaining moment equation gives \(J_0=0\). The quotient is a point.

For a first-framing singleton and any second-framing three-box diagram, both framing maps are nonzero and there is no cross arrow from \(V_0\). The moment relation therefore forces \(J_0=0\); all other nonzero arrows are fixed by stability and gauge. For a diagram entirely at the second framing, there is no allowed \(J\)-source when \(q\ge7\), and the commuting diagram data give a point.

### Lee–Yang change

At \(q=5\), only one new arrow occurs in these dimension vectors: the entirely second-framing row \((\varnothing,(4))\) has weights \(-3,-1,1,3\), allowing \(J:V_3\to W_0\). Its coefficient is free, giving the [long-chain affine line](../../geometric-polarization/fixed-locus/README.md) at \(d=q-1\). All other quotients above are unchanged. Thus

\[
\mathfrak M(2,4)^\lambda
\cong9\mathbb A^1\ \sqcup\
(\mathbb P^1\times\mathbb A^1)\ \sqcup\ 9\{\mathrm{pt}\}
\qquad(q=5).
\tag{5}
\]

## Compact image and displacement

Let \(\Phi_+=p_!j^*\) use the \(t\to0\) attracting set. For a smooth fixed component \(F\) with \(n_+\) positive tangent weights,

\[
\Phi_+\mathbb Q_{\mathfrak M(2,d)}[4d]|_F
\cong\mathbb Q_F[4d-2n_+],
\tag{6}
\]

up to the Tate twist. The affine-fibration statement used here is the classical Białynicki–Birula theorem; see [the original paper](https://annals.math.princeton.edu/1973/98-3/p05). It applies over these nonproper fixed components by taking a smooth equivariant projective completion and restricting its attracting affine fibration to \(F\). An orbit lying in the invariant closed boundary cannot limit to a point of \(F\), so the attracting fibration over \(F\) remains entirely inside the original Gieseker open subset.

The natural compact-to-ordinary cohomology map on \(\mathbb A^1\) is zero. Künneth and (4) show that it is also zero on \(\mathbb P^1\times\mathbb A^1\). This vanishing is unaffected by the shift or Tate twist in (6). Hence only the point components contribute to the compact image in degrees three and four. This is proved from their geometry, not inferred from the absence or presence of tangent zero weights.

Use \(t\) to record half the displacement, so a surviving point with shift \([2p]\) contributes \(t^p\). The [exact degree-four character calculation](tangent.py), with [saved output](tangent.json), gives

\[
G_4(t)=
\begin{cases}
5+4t,&q=5,\\
5+4t+t^2,&q\ge7\text{ odd}.
\end{cases}
\tag{7}
\]

The finite \(q=5,7\) tangent data are reused from the [existing monomial calculation](../isolated.json). All weights are also stored symbolically as affine functions of \(q\); their signs are certified uniformly for \(q\ge9\). Some individual labels exchange their displacement between \(q=7\) and \(q=9\), because a weight \(q-8\) changes sign. The total polynomial (7) is unchanged. No assertion that individual labels are parameter-independent PBW vectors is made.

## Degree-three input

The semismall subtraction at degree four requires the degree-three compact image. Its ten monomial points have distinct weight dimension vectors. The three first-framing diagrams of size three, and the two first-framing two-box diagrams accompanied by a second-framing singleton, give five affine lines. Their scalar equations are the same free-\(J_0\) or cross-arrow equations described above. The three entirely second-framing diagrams and the two first-framing singletons with a second-framing two-box diagram give five points. No extra \(J\)-source occurs for any odd \(q\ge5\). Therefore

\[
\mathfrak M(2,3)^\lambda\cong5\mathbb A^1\sqcup5\{\mathrm{pt}\}.
\]

The [degree-three extraction and symbolic tail](degree_three.py), with [saved data](degree-three.json), gives

\[
G_3(t)=3+2t
\qquad(q\ge5\text{ odd}).
\tag{8}
\]

The completed lower-degree geometry gives \(G_0=1\), \(G_1=1\), and \(G_2=2+t\).

## Removing the symmetric-product summand

Let \(U_d(t)\) record the same compact-image displacement on \(IC(\mathcal U_{SL_2}^d)\). The Gieseker–Uhlenbeck semismall decomposition has multiplicity one for each bubble partition: [BFN, Theorem 5.1.1](https://arxiv.org/html/1406.2381v5). Hyperbolic restriction commutes with the relevant proper pushforward, and the natural compact-to-ordinary cohomology map respects direct sums.

Each symmetric-product bubble factor has displacement zero. Its normalization is a product of symmetric powers of \(\mathbb A^2\); these are rationally smooth, and the positive attractor is the corresponding product of symmetric powers of \(\mathbb A^1\), an affine space of half the complex dimension. Its hyperbolic compact image is therefore one copy of \(\mathbb Q[0]\). The resulting finite-degree convolution is

\[
G_d(t)=\sum_{j=0}^d p(d-j)U_j(t),
\tag{9}
\]

where \(p(n)\) is the ordinary partition number. This is an additive statement about compact-image dimensions; it does not identify a Heisenberg-orthogonal basis inside the Virasoro module.

With \(p(0),\ldots,p(4)=(1,1,2,3,5)\), the preceding data give

\[
U_0=1,\quad U_1=0,\quad U_2=t,\quad U_3=t,
\]

\[
\boxed{
U_4(t)=
\begin{cases}
t,&q=5,\\
t+t^2,&q\ge7\text{ odd}.
\end{cases}}
\tag{10}
\]

This is the first weight where two nonzero Virasoro PBW lengths coexist for \(q\ge7\). The degree-four compact-image calculation has exactly one direction at each expected displacement, and removes the length-two direction at the Lee–Yang singular charge.

## Limit of the conclusion

Equation (10) proves a graded-dimension match. It does not show that the displaced-degree filtration, transported through a particular fixed-point basis or auxiliary Heisenberg removal, equals \(G_p\) as a subspace of the prescribed Virasoro module. Nor does it compare the corresponding duality with the actual twisted Shapovalov form. These are separate requirements even at weight four, and the parent investigation tests that distinction directly.
