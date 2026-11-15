# Exterior frame and the uniform metric bridge

The full one-color exterior metric has an exact multiplication-frame kernel. Its algebraic image is the complete cluster space, but an all-length lower frame bound remains unproved. A uniform bound does hold through length three:

\[
Q_{1,1}=2g_1,\qquad
Q_{1,2}\succeq\frac{18}{5}g_2,\qquad
Q_{1,3}\succeq\frac{12}{5}g_3
\tag{1}
\]

on the respective nonzero one-color cluster spaces, at every conformal weight. The cubic estimate below uses the exact Schur projection identities already established in the repository. It is pending independent review.

## Exact multiplication frame

Let \(H=D_1\) be the Bergman space on the disk with kernel
\(K_1(z,w)=(1-z\bar w)^{-2}\), and let \(V=D_2\) have kernel
\(K_2(z,w)=(1-z\bar w)^{-4}\). Pointwise multiplication
\(\mu:H\otimes H\to V\) is a coisometry because \(K_1^2=K_2\). Put \(J=\mu^*\).

At length \(p\), let

\[
\mathcal A_p=\bigwedge^p H,\qquad
\mathcal K_p=\overline{\Delta_p^2\mathbb C[z_1,\ldots,z_p]^{S_p}}
\subset\operatorname{Sym}^pV,
\]

where the closure uses the positive oscillator norm. The physical exterior map is

\[
E_p=2^{p/2}\sqrt{p!}\,
(\operatorname{Alt}\otimes\operatorname{Alt})J^{\otimes p},
\qquad Q_{1,p}=E_p^*E_p.
\tag{2}
\]

Its adjoint is a scaled pointwise product:

\[
E_p^*(f\otimes g)
=2^{p/2}\sqrt{p!}\,f(z)g(z),
\qquad f,g\in\mathcal A_p.
\tag{3}
\]

The unscaled multiplication map \(T_p:\mathcal A_p\otimes\mathcal A_p\to\mathcal K_p\) is bounded, being the restriction of the tensor product of the coisometries \(\mu\), and

\[
Q_{1,p}=2^pp!\,T_pT_p^*.
\tag{4}
\]

The polynomial image is all of \(\Delta_p^2\operatorname{Sym}_p\): products of alternants include \(\Delta_p^2s_\lambda\). This proves dense range, not surjectivity on the Hilbert completion.

The alternating Bergman space has kernel

\[
K_{\mathcal A_p}(z,w)
=\frac1{p!}\det\!\left[(1-z_i\bar w_j)^{-2}\right]_{i,j=1}^{p}.
\]

This follows directly by antisymmetrizing the product kernel; the normalized alternant basis and the same determinant formula appear in [Misra–Roy–Zhang, Proposition 2.2](https://arxiv.org/html/1106.3868v1). Therefore the integral kernel of the frame operator \(Q_{1,p}\), relative to the oscillator measure, is exactly

\[
\boxed{\qquad
\mathcal F_p(z,w)=
\frac{2^p}{p!}
\det\!\left[(1-z_i\bar w_j)^{-2}\right]^2.
\qquad}
\tag{5}
\]

This is the kernel of an operator on the oscillator space. It must not be confused with the reproducing kernel for the norm \(Q_{1,p}\): the latter involves the inverse frame operator on its range.

For \(C_{ij}=(1-z_i\bar w_j)^{-1}\), the Cauchy and Borchardt determinant identities give the equivalent factorization

\[
\mathcal F_p(z,w)=
\frac{2^p}{p!}\,
\Delta_p(z)^2\overline{\Delta_p(w)^2}
\frac{\operatorname{per}(C)^2}
{\prod_{i,j}(1-z_i\bar w_j)^2}.
\tag{6}
\]

Thus the correct vanishing ideal is explicit in the kernel. Factoring out that ideal does not remove the remaining norm-comparison problem.

## What a lower frame bound means

A weight-uniform estimate \(Q_{1,p}\succeq a_pg_p\), \(a_p>0\), is equivalent to all of the following:

* \(T_p\) maps onto the complete Hilbert space \(\mathcal K_p\).
* \(T_p\) has a bounded minimal-norm right inverse.
* Every \(f\in\mathcal K_p\) admits a Hilbert-tensor factorization \(f=T_pu\) with
  \[
  \|u\|_{\mathcal A_p\otimes\mathcal A_p}^2
  \le\frac{2^pp!}{a_p}\|f\|_{g_p}^2.
  \]

Here the tensor norm is the Hilbert norm, not the projective weak-product norm \(\inf\sum_j\|f_j\|\|g_j\|\). Results about ordinary weak factorization of Bergman spaces do not automatically establish this estimate.

Equivalently, it is a uniform principal-angle estimate for \(J^{\otimes p}\mathcal K_p\) against the exterior Schur support. Algebraic injectivity in each finite weight only rules out exact zero singular values; it does not rule out a sequence tending to zero as the weight increases. The known determinant kernels for the symmetrized polydisc supply the exact model but do not themselves supply this lower estimate.

## Uniform bridge at length three

Use the current pair space \(W=\operatorname{Sym}^2D_1\) with metric \(\tfrac12\operatorname{Tr}(ZZ^*)\), so the tangent \(D_2\) is isometrically embedded. On two \(W\) factors the exterior square is \(6P_{22}\), while the fully symmetric four-current projection is \(F_4=I-P_{22}\).

On the one-color cluster pair space, only channels with lowest weight \(\ell\ge6\) survive. With \(C=\ell(\ell-1)\ge30\),

\[
\frac{Q_{1,2}}{g_2}
=4-\frac{288}{C(C-6)}
\ge\frac{18}{5}.
\]

Consequently \(P_{22}\succeq3I/5\), hence \(F_4\preceq2I/5\), as compressed quadratic forms on a clustered tangent pair.

On three tangent factors, write
\(\mathcal A=F_{12}+F_{13}+F_{23}\). Each pair of a fully clustered cubic vector lies in the clustered pair space, so

\[
\mathcal A\preceq\frac65I.
\tag{7}
\]

The exact [six-current Schur decomposition](../odd-quartic-gap/exterior/analytic.md) is

\[
\mathcal A=3P_6+\frac43P_{42}
\succeq\frac43(I-P_{222}),
\qquad
Q_{1,3}=24P_{222}.
\tag{8}
\]

Combining (7) and (8) gives \(P_{222}\succeq I/10\), hence
\(Q_{1,3}\succeq12g_3/5\). This proves the cubic part of (1), including every global descendant.

## Remaining all-length question

The [ground-channel result](ground.md) shows that the first surviving cluster tower has a favorable reference-to-oscillator ratio growing at least exponentially in \(p\). The [fixed-factor analysis](fixed-factor.md) shows why retaining only a fixed alternant factor does not control the full Hilbert frame uniformly in weight.

Neither statement bounds the smallest singular value on all higher-weight multiplicity spaces. The cubic first-moment argument also does not give an all-\(p\) bound: for more tensor factors, controlling the sum of pair Schur projections does not force a quantitative amount of the full exterior Schur component. A general frame lower bound, with usable dependence on \(p\), remains missing.
