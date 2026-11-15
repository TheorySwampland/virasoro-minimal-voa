# Even parameter seven sector

Status: complete argument for the positive quartic orthogonal layer at \(q=7\) in every even quasiprimary weight \(h\ge30\), with an analytic tail and exact scalar prefix certificate. The proof controls the surviving double-pair line and its coupling to the complementary kernel. The result remains pending independent review. The [parameter-seven theorem](theorem.md) assembles the remaining finite weights and the odd quasiprimary case.

## Block

At even weight \(h\ge30\), let \(\mathcal C_h\) be the actual triple-cluster degree-four symbol space, and let \(\mathcal K_h\) be the kernel of \(F\mapsto F(X,X,Y,Y)\). Its oscillator-orthogonal complement in \(\mathcal C_h\) is the surviving double-pair line \(\mathbb Cd_h\).

The [cluster recoupling argument](../q7-even-recoupling/README.md), together with the combined anchor estimate, proves the following lower bound for the quartic form after quadratic Schur subtraction:

\[
S_{[2]}|_{\mathcal K_h}\succeq m\,g_4,
\qquad
m=\frac{2166882203}{155842050}>13.
\]

Use the quasiprimary projection of the actual field product

\[
Q=:TT:-\frac3{10}\partial^2T
\]

as a lift of the double-pair line, subtracting its quadratic projection. The [exact rational four-point calculation](double-pair/README.md) gives

\[
S_{[2]}(d_h,d_h)>2600\,g_4(d_h,d_h)
\qquad(h\ge24).
\]

Here the notation for the line form refers to this chosen lift; its top symbol in the quotient is \(d_h\). The raw product symbol and \(d_h\) differ by the leading symbol of a genuine null vector, and their oscillator norms obey the stated projection inequality. The mixed block must be computed with the same lift. The later cubic Schur subtraction is positive semidefinite and may be discarded consistently on the entire block.

The remaining block condition is

\[
\frac{\|S_{[2]}(d_h,\cdot)|_{\mathcal K_h}\|_{g_4^{-1}}^2}
{g_4(d_h,d_h)}<2600m.
\tag{1}
\]

A bound by \(30000\) suffices, since \(2600m>30000\). The functional estimates below prove this condition uniformly, without constructing a growing Virasoro Gram matrix.

## Exact mixed functional

Set \(C=27\sqrt6\), \(c=-68/7\), \(A_c=-31/35\), and \(N_Q=6324/245\). For an oscillator polynomial \(F\in\mathcal K_h\), the [conformal-transformation calculation](double-pair/mixed-functional.md) gives

\[
S_{[2]}(d_h,F)
=C\left[
N_Q I_8(F)
+24cA_c^2J_4(F)
-\frac{P_M(x)}{P_T(x)}\frac c2I_4(F)
\right],
\quad x=h(h-1),
\]

where

\[
I_\alpha(F)=\int_{[0,1]^4}\operatorname{per}_\alpha(G(t_i,t_j))F(t_1,t_2,t_3,t_4)\,dt,
\]

\[
J_4(F)=\int_{[0,1]^2}
\left[16t(1-t)s(1-s)+4G(t,s)^2\right]F(0,1,t,s)\,dt\,ds,
\]

and \(G(t,s)=\min(t,s)(1-\max(t,s))\). The omitted pure endpoint term is proportional to \(F(0,0,1,1)\), which vanishes on \(\mathcal K_h\).

The squared oscillator norm of the unprojected source symbol is

\[
G_h=2\frac{\Gamma(h)^2}{\Gamma(2h-1)}P_G(x),
\]

with \(P_G\) given explicitly in the line note. The actual clustered line retains at least \(999/1000\) of this norm for \(h\ge28\), by the established triple/double-channel overlap estimate. Every functional bound in this reduction includes that normalization.

## Established mixed estimate

The [eight-power permanent argument](mixed-permanent.md) proves normalized squared norm less than \(5/4\) for \(CN_QI_8\). The [quadratic-functional estimate](quadratic-functional.md) proves normalized squared norm less than \(3/250\) for the \(I_4\) subtraction. Their combined normalized norm is therefore less than \(5/4\).

The [exact endpoint prefix](endpoint-prefix.md) proves the normalized squared endpoint norm is less than \(26000\) at each of the nineteen even weights \(30\le h\le66\). The [analytic endpoint tail](endpoint-tail.md) proves the same bound at every even \(h\ge68\). Together they give

\[
\frac{\|C\,24cA_c^2J_4|_{\mathcal K_h}\|_{g_4^{-1}}}
{\sqrt{g_4(d_h,d_h)}}<\sqrt{26000}<162
\qquad(h\ge30\text{ even}).
\tag{2}
\]

These certificates use the same centered homogeneous reproducing kernel. The finite part consists of exact rational polynomial integrals; the tail follows from an analytic coefficient bound. Neither part assumes that bounded positivity checks continue beyond their proved range.

Combining (2) with the smooth-term estimate gives

\[
\frac{\|S_{[2]}(d_h,\cdot)|_{\mathcal K_h}\|_{g_4^{-1}}^2}
{g_4(d_h,d_h)}
<\left(162+\frac54\right)^2<26896<30000<2600m.
\]

Thus (1) holds at every even \(h\ge30\). The Schur complement of the positive kernel block is strictly positive on the surviving line, so the entire quadratic-subtracted quartic block is positive definite. Removing the negative cubic layer adds a positive semidefinite form. Genuine lower null vectors pair to zero with all states, so this yields the required positive degree-four orthogonal layer in the simple \(q=7\) quotient. Its global descendants retain that sign.

## Other mechanism

The same line admits a [six-fermion bound](six-line.md) and a sharper decaying estimate from the [generic-charge cubic defect](double-pair/cubic-defect.md). These explain why the diagonal remains positive despite the failure of the older scalar pair bound. They do not by themselves control mixed terms involving the retained positive six-boson sector. The proof above instead uses the exact mixed functional and the endpoint certificates.
