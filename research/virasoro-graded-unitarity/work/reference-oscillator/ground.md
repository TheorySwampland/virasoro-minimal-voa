# Exterior metric on the lowest one-color cluster

The lowest surviving one-color cluster does not exhibit collapse of the exterior reference metric relative to the oscillator metric. At length \(p\) and conformal weight \(p(p+1)\), the nonzero relative eigenvalue is exactly

\[
\lambda_p=
2^p p!\,\|\Delta_p^2\|_{D_2^{\otimes p}}^2.
\tag{1}
\]

It obeys the all-\(p\) lower bound

\[
\boxed{\quad
\lambda_p\ge
p!(2p)!\left[\frac6{p(p+1)(p+2)}\right]^p
\ge
2\sqrt2\,\pi e^{-3}\,p
\left(\frac{24}{e^3}\right)^p.
\quad}
\tag{2}
\]

Since \(24/e^3>1\), this ground-channel reference-to-oscillator ratio grows at least exponentially. The result only concerns the single lowest cluster tower. It supplies no lower bound on the higher-weight multiplicity spaces and does not prove a global metric bridge.

## Normalization

Let \(D_1\) have the holomorphic disk norm \(\|z^j\|^2=1/(j+1)\), and \(D_2\) the norm

\[
\|z^j\|^2=\frac{j!}{(4)_j}.
\]

Diagonal multiplication \(\mu:D_1\otimes D_1\to D_2\) is a coisometry, because the product of the two \(D_1\) reproducing kernels is the \(D_2\) kernel. Hence \(J=\mu^*\) is an isometry.

The physically normalized tangent matrix \(P\) is \(\sqrt2J\) relative to the leading stress oscillator metric. On length \(p\), the exterior map therefore has the form

\[
E_p=2^{p/2}\sqrt{p!}\,
(\operatorname{Alt}\otimes\operatorname{Alt})J^{\otimes p},
\tag{3}
\]

where the domain is the symmetric oscillator tensor space, and the target is
\(\bigwedge^pD_1\otimes\bigwedge^pD_1\).

The lowest Slater polynomial is \(\Delta_p\), and

\[
\|\Delta_p\|_{D_1^{\otimes p}}^2
=p!\prod_{j=0}^{p-1}\frac1{j+1}=1.
\]

At the first nonzero cluster weight, the target has one basis vector
\(\Delta_p\otimes\Delta_p\). Applying the adjoint of (3) gives

\[
E_p^*(\Delta_p\otimes\Delta_p)
=2^{p/2}\sqrt{p!}\,\Delta_p^2.
\]

The image is the one-dimensional lowest cluster line. The unique nonzero eigenvalue of \(E_p^*E_p\), equivalently of \(E_pE_p^*\), is its squared norm, proving (1). Global descendants retain the same relative eigenvalue because both forms are globally contravariant.

## Disk-to-circle estimate

The \(D_2\) probability measure is

\[
d\mu_2(z)=\frac3\pi(1-|z|^2)^2\,d^2z.
\]

Write \(z_i=r_ie^{i\theta_i}\). For every pair,

\[
|r_ie^{i\theta_i}-r_je^{i\theta_j}|^2
=(r_i-r_j)^2+
r_ir_j|e^{i\theta_i}-e^{i\theta_j}|^2
\ge r_ir_j|e^{i\theta_i}-e^{i\theta_j}|^2.
\]

Multiplying the squares over all pairs gives

\[
|\Delta_p(z)|^4
\ge
\left(\prod_i r_i^{2(p-1)}\right)
|\Delta_p(e^{i\theta})|^4.
\tag{4}
\]

The radial moment is

\[
\int_0^1 3t^{p-1}(1-t)^2\,dt
=\frac6{p(p+1)(p+2)}.
\]

The angular integral is the exact constant term

\[
\int_{\mathbb T^p}|\Delta_p(e^{i\theta})|^4
\prod_i\frac{d\theta_i}{2\pi}
=\operatorname{CT}\prod_{i\ne j}(1-z_i/z_j)^2
=\frac{(2p)!}{2^p}.
\tag{5}
\]

For a self-contained proof of the final identity, set
\(D(a)=\operatorname{CT}\prod_{i\ne j}(1-z_i/z_j)^{a_i}\) for nonnegative integers \(a_i\). When every \(a_i>0\), the rational identity

\[
\sum_i\prod_{j\ne i}(1-z_i/z_j)^{-1}=1
\]

implies \(D(a)=\sum_iD(a-e_i)\). If \(a_i=0\), taking the constant term in \(z_i\) removes that variable and reduces to the same problem in one fewer variable. These are exactly the recurrence and boundary conditions of
\((\sum_i a_i)!/\prod_i a_i!\), proving the formula by induction. Taking all \(a_i=2\) gives (5).

Integrating (4) and inserting (5) yields

\[
\|\Delta_p^2\|^2
\ge\frac{(2p)!}{2^p}
\left[\frac6{p(p+1)(p+2)}\right]^p.
\]

Together with (1), this is the first inequality in (2).

## Explicit growth

The elementary lower Stirling bound gives

\[
p!(2p)!\ge
2\sqrt2\,\pi p\left(\frac{4p^3}{e^3}\right)^p.
\]

Moreover
\((1+1/p)^p(1+2/p)^p\le e^3\).
Substitution proves the second inequality in (2).

The natural independent-particle scale is \(2^p g_p\); inequality (2) alone does not prevent loss relative to that larger normalization. The metric bridge needed to transfer oscillator estimates is instead a lower bound for \(Q_{1,p}/g_p\), and the ground channel satisfies a favorable bound in that normalization. Higher-weight singular values remain the essential unresolved part.
