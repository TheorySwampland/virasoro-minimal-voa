# Cubic cumulant reduction

Status: algebraic derivation of the coherent-kernel reduction and the pairwise formula for the cubic coefficient. Together with the [Racah bound](../degree-three/racah/README.md), ordinary unitarity at \(c=1\), and the explicit weight-six computation, this supplies an all-weight proof through filtration degree three. The resulting theorem remains pending independent review.

## Coherent kernel

Work in the universal vacuum Virasoro module \(M_c\), with its Shapovalov form \(S_c\). Put \(E_n=L_{-n}\), \(n\ge2\), and introduce formal coordinates \(z_n\) of weight \(n\). The coherent vector and its kernel are

\[
v(z)=\exp\!\left(\sum_{n\ge2}z_nE_n\right)\Omega,
\qquad
K_c(z,\bar w)=S_c(v(z),v(w)).
\]

All formal identities below are finite in each total conformal weight. Coefficients of \(K_c\) are polynomials in \(c\). Symmetrized PBW gives a filtration-preserving vector-space isomorphism between the derivatives of \(v\) and \(\operatorname{Sym}(D_2)\), where

\[
D_2=\operatorname{span}\{E_n\Omega:n\ge2\}
\]

is the positive lowest-weight \(\mathfrak{sl}_2\) module of lowest weight two.

The coproduct \(L_n\mapsto L_n\otimes1+1\otimes L_n\) takes central charge \(c+d\) to the tensor product of charges \(c\) and \(d\), sends the vacuum to the tensor vacuum, and preserves the normalized contravariant form. Exponentials factor across tensor factors, so

\[
K_{c+d}(z,\bar w)=K_c(z,\bar w)K_d(z,\bar w).
\]

Since \(K_0=1\), the formal logarithm is additive in the polynomial parameter \(c\). Therefore there is a real formal kernel \(F\), independent of \(c\), such that

\[
K_c=\exp(cF).
\]

Its degree-\((1,1)\) term is the positive form

\[
A(z,\bar w)=\sum_{n\ge2}\frac{n^3-n}{12}z_n\bar w_n.
\]

## Coordinate choice

Let \(\Phi(z)\) be defined by

\[
A(\Phi(z),\bar w)=\left.\frac{d}{dt}F(z,t\bar w)\right|_{t=0}.
\]

Then \(\Phi(z)=z+O(z^2)\), so it has a unique formal inverse. Apply \(\Phi^{-1}\) to both arguments. In the resulting coordinates, still denoted \(z,w\),

\[
F_{a1}=F_{1a}=0\quad(a\ge2),\qquad F_{11}=A.
\]

This is a purely formal version of Bochner coordinates. It is real, weight-preserving, independent of \(c\), and triangular for the stress-tensor-length filtration: a derivative of order \(p\) changes only by vectors of length less than \(p\). Its action on the associated graded is the identity.

The coordinates can be used \(\mathfrak{sl}_2\)-equivariantly. Here is why this does not require an extra choice. The center-free Witt subalgebra spanned by \(L_n\), \(n\le1\), is the vector-space sum of \(\operatorname{span}\{L_{-n}:n\ge2\}\) and the global \(\mathfrak{sl}_2\). Formal factorization therefore gives a \(c\)-independent global \(\mathfrak{sl}_2\) action on the coherent coordinates, fixing the origin. No central term is introduced: commutators with a mode of index at most one cannot produce a nonzero Virasoro cocycle. The real form whose generators are skew-adjoint for \(S_c\) preserves \(K_c\), hence \(F\). Differentiating this invariance in the second argument at the origin shows

\[
\Phi(g\cdot z)=Dg_0\,\Phi(z).
\]

Thus the new coordinate action is the linear tangent action. After complexification, this proves the claimed \(\mathfrak{sl}_2\) equivariance. In particular, the order-\(p\) coherent derivatives form a \(c\)-independent \(\mathfrak{sl}_2\)-equivariant complement \(U_p\cong\operatorname{Sym}^pD_2\) to \(G_{p-1}\) in \(G_p\).

## Gram block

Let \(g_p\) denote the positive bosonic Fock form on \(\operatorname{Sym}^pD_2\), whose coherent kernel is \(A^p/p!\). Expanding \(\exp(cF)\) through degree three gives exactly

\[
S_c|_{U_2}=c^2g_2+cF_{22},
\]

\[
S_c|_{U_3}=c^3g_3+c^2AF_{22}+cF_{33},
\]

\[
S_c(U_2,U_3)=cF_{23},
\qquad
S_c(U_1,U_p)=0\quad(p\ge2).
\]

In particular, there is no quadratic term in the mixed block. Its disappearance is the precise benefit of the coordinate change; it is not an approximation at large \(|c|\).

Write \(R_2\) for the self-adjoint operator represented by \(F_{22}\) relative to \(g_2\). The [length-two calculation](../form/length-two.md) implies that on the irreducible two-particle summand of even lowest weight \(\ell\ge4\),

\[
R_2=r_\ell I,
\qquad
r_\ell=\frac{288(\ell^2-\ell-1)}{(\ell-3)(\ell-2)(\ell-1)\ell(\ell+1)(\ell+2)}.
\]

The two-particle complement is unique as an \(\mathfrak{sl}_2\) module, since \(D_2\) does not occur in \(\operatorname{Sym}^2D_2\); therefore this is the same operator as the one obtained from the quasiprimary computation.

Let \(B\) represent \(AF_{22}\) relative to \(g_3\). Multiplication of coherent kernels is the usual symmetrization of tensor-product forms. With the factorial normalization above, it gives the exact identity

\[
B=R_{2,12}+R_{2,23}+R_{2,31}
\quad\text{on }\operatorname{Sym}^3D_2.
\]

For example, if \(R_2=rI\), the left kernel is \(rA^3/2=3r(A^3/6)\), agreeing with the sum of three pair operators. More generally, polarization gives the displayed identity for every two-particle operator.

This identifies the intrinsic cubic coefficient with the pair-Casimir expression used by the Racah calculation. It is valid in every weight and is preserved upon restricting to quasiprimary vectors.

## Schur complement

Fix a quasiprimary weight \(h\), and use \(g_3\) to identify cubic forms with self-adjoint operators. Write \(C\) for \(F_{33}\). At odd \(h\), there is no quadratic quasiprimary and the cubic layer divided by \(c\) is

\[
\mathcal F_h(c)=c^2I+cB+C.
\]

At even \(h\ge6\), the quadratic quasiprimary space is one-dimensional. Normalize its \(g_2\) norm to one and write \(m\) for the mixed block \(F_{23}\). Then

\[
\mathcal F_h(c)=c^2I+cB+C-\frac{m^*m}{c+r_h}.
\]

These are exact identities wherever \(c+r_h\ne0\). For \(c=-t\) with \(t\ge22/5\) and \(h\ge6\), the denominator is negative; the Schur correction therefore contributes a positive semidefinite operator to \(\mathcal F_h(-t)\).

## Positive-charge comparison

Ordinary unitarity at \(c=1\) gives \(S_1|_{U_3}\ge0\), hence

\[
I+B+C\ge0.
\]

No assumption about graded unitarity is used here. Take one free boson with \([a_m,a_n]=m\delta_{m+n,0}\), \(a_n^*=a_{-n}\), \(a_n\Omega=0\) for \(n\ge0\), and \(\|\Omega\|=1\). The operators

\[
L_n=\frac12\sum_{m\in\mathbb Z}:a_m a_{n-m}:
\]

have central charge one and satisfy \(L_n^*=L_{-n}\). The universal vacuum module maps into this positive Fock space. By normalization and contravariance, its Shapovalov form is the pulled-back positive form; no simplicity or injectivity claim is needed. Consequently,

\[
\mathcal F_h(-t)\ge(t+1)\bigl((t-1)I-B\bigr).
\]

An exact stronger difference, using the cubic Schur complement at \(c=1\), is

\[
\mathcal F_h(-t)=\mathcal F_h(1)
+(t+1)\bigl((t-1)I-B\bigr)
+m^*m\left(\frac1{t-r_h}+\frac1{1+r_h}\right),
\]

with the final term omitted at odd weights. The quadratic form at \(c=1\) is positive, so \(\mathcal F_h(1)\ge0\).

Thus the unknown six-point cumulant \(F_{33}\) does not need an explicit evaluation or an independent sign estimate. A sufficiently strong upper bound on the pair operator \(B\) supplies cubic positivity at negative central charge.

## Boundary application

The [Racah calculation](../degree-three/racah/README.md) gives, for \(h\ge8\),

\[
B\le\frac{521}{70}I.
\]

For \(q\ge7\), \(t=-c_q\ge68/7\), and

\[
t-1\ge\frac{61}{7}>\frac{521}{70}.
\]

The positive-charge comparison therefore proves strictly positive \(\mathcal F_h(c_q)\), equivalently strictly negative cubic Shapovalov layers, at every such weight.

At \(q=5\), the weight-four singular vector supplies a cubic radical line \(e_h\) in each existing cubic quasiprimary space. Its top symbol is the symmetrization of the lowest two-particle channel tensored with a spectator. The Bochner coordinate change preserves this symbol. The Racah calculation identifies this line with the range of the sum of lowest-pair projections and gives on its \(g_3\)-orthogonal complement

\[
B|_{e_h^\perp}\le3r_6I=\frac{87}{70}I.
\]

Since \(t=22/5\) gives \(t-1=17/5>87/70\), the same comparison proves strict positivity on \(e_h^\perp\). The line \(e_h\) is an actual null direction because it is represented by the singular ideal, so the entire cubic form is positive semidefinite with precisely that radical. Dividing by the simple-module radical gives the required cubic sign.

Weight six is exceptional for the pair estimate and is handled by the explicit one-dimensional formula. There is no cubic quasiprimary at weight seven. Descendant towers preserve signs, so these quasiprimary conclusions extend to every conformal weight.
