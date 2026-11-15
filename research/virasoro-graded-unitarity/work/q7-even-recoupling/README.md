# Even parameter seven cluster compression

**Status: complete compression and kernel estimate, not independently reviewed.** At every even quasiprimary weight \(h\ge30\), this component argument proves that the \(q=7\) quartic Schur form is strictly positive on the codimension-one kernel of the double-pair restriction. The subsequent [parameter-seven theorem](../q7-even-sector/theorem.md) supplies the remaining sector argument and exact finite prefix, proving the full statement through degree four at every weight. Together with the other model parameters, degree four is complete; filtration degree \(p\ge5\) remains.

## Actual cluster space

Fix even excitation \(N=h-8\). Work in the positive oscillator realization of \(\operatorname{Sym}^4D_2\). Let \(P=P_{12}\) be the lowest-pair projection and \(P_{\mathrm{sym}}\) the full symmetrizer. The \(q=7\) symbol complement is

\[
\mathcal C_N=\{F:\ F\text{ symmetric and translation invariant},\ \deg F=N,\ F(X,X,X,Y)=0\}.
\]

Let \(\phi\) be the unit triple-ground quasiprimary in the \(123|4\) coupling, and let \(\psi\) be the unit double-pair quasiprimary in the \(12|34\) coupling. Define

\[
s=\frac{(4)_N}{(12)_N},\quad b=\sqrt s,\quad
g=P_{\mathrm{sym}}\phi,\quad v=P_{\mathrm{sym}}\psi.
\]

Set \(u=(\phi+(34)\phi)/2\), consistently with the notation below.

Choose the phases so that the overlaps are positive. The [even pair identities](../even-quartic/pair/README.md) give

\[
G:=\|g\|^2=\frac{1+3s}{4},\qquad
\langle g,v\rangle=b,\qquad
Pg=\frac{u+b\psi}{2}.
\]

Within the symmetric quasiprimary space, \(\mathcal C_N=g^\perp\). Thus its orthogonal projector is \(P_{\mathcal C}=P_{\mathrm{sym}}-|g\rangle\langle g|/G\). This projection is necessary at even degree.

## Cluster and line projection

On the pair-ground range symmetric in spectators 3 and 4, put

\[
T=6PP_{\mathrm{sym}}P=I+|\psi\rangle\langle\psi|+4K,
\]

with \(K\) the compressed overlapping-pair recoupler. The actual cluster compression is

\[
T_{\mathcal C}=6PP_{\mathcal C}P
=T-\frac6{1+3s}|u+b\psi\rangle\langle u+b\psi|.
\tag{1}
\]

It has the same nonzero spectrum as \(A_{\mathcal C}=P_{\mathcal C}(\sum P_{ij})P_{\mathcal C}\). The exact relation \(Tu=3u+3b\psi\) implies \(T_{\mathcal C}u=0\).

The double-pair restriction \(F\mapsto F(X,X,Y,Y)\) has Riesz vector

\[
v_{\mathcal C}=P_{\mathcal C}v=v-\frac bGg.
\]

Let \(\mathcal K_N=\mathcal C_N\cap v_{\mathcal C}^\perp\) be its kernel, and write \(d=\langle\psi,T_{\mathcal C}\psi\rangle=6\|v_{\mathcal C}\|^2\). Since \(Pv_{\mathcal C}=T_{\mathcal C}\psi/6\), the pair-space operator for this actual kernel is

\[
T_{\mathcal K}=6PP_{\mathcal K}P
=T_{\mathcal C}-\frac{|T_{\mathcal C}\psi\rangle\langle T_{\mathcal C}\psi|}{d}.
\tag{2}
\]

The nonzero spectrum of (2) equals that of \(A_{\mathcal K}=P_{\mathcal K}(\sum P_{ij})P_{\mathcal K}\). In particular \(T_{\mathcal K}\psi=T_{\mathcal K}u=0\). Formula (2) retains the additional line projection that is absent in an uncompressed mixed-spin model.

## Uniform kernel estimate

For \(F\in\mathcal K_N\), its pair restriction \(F(X,X,z,w)\) is divisible by

\[
(X-z)^2(X-w)^2(z-w)^2.
\]

The first two factors follow from symmetric triple clustering; the last follows from the imposed double-pair zero and spectator symmetry. Hence the range of \(T_{\mathcal K}\) lies in the even mixed-spin hard-core space \(\mathcal U_N\) of [the kernel estimate](kernel/README.md).

Vectors in \(\mathcal U_N\) are orthogonal to both \(u\) and \(\psi\). On this space the quadratic form of (1) is \(I+2(K_z+K_w)\). The subtraction in (2) is positive semidefinite, so

\[
T_{\mathcal K}\preceq I+2(K_z+K_w)
\]

as a quadratic-form comparison on its range. No invariance of \(\mathcal U_N\) under the separate recouplers is needed.

The new even Racah certificate proves

\[
K_z+K_w\prec\frac{253}{900}I\qquad(N\ge22\text{ even}).
\]

Therefore the actual quartet kernel obeys

\[
\boxed{\quad A_{\mathcal K}\preceq\frac{703}{450}I\qquad(h\ge30\text{ even}).\quad}
\tag{3}
\]

This is an all-weight tail statement. Its proof uses exact Racah moments and positive polynomial coefficients after a shift, not an extrapolation from a finite scan.

## Quartic positivity on the kernel

At \(t=-c_7=68/7\), the pair monotonicity inequalities and (3) give, as restricted quadratic forms,

\[
\mathcal R_4\preceq\frac{30493}{3500}I,
\qquad
\mathcal E_4\preceq\frac{16451}{3500}I.
\]

Use the [combined quadratic Schur estimate](../even-quartic/schur.md), with \(\gamma(t)=284/15\) and the established \(\eta_h\le\eta_{20}=4/3927\). The two-current cost is at most \(4347189/1514500\). The remaining normalized margin is

\[
6(t-2)\left(t+1-\frac{30493}{3500}\right)
-\frac{284}{15}\frac{16451}{3500}
-\frac{4347189}{1514500}
=\frac{127463659}{159022500}>0.
\]

Multiplying by \(a=t(t+1)/6=850/49\) gives the raw lower bound \(2166882203/155842050\) on \(\mathcal K_N\). The favorable cubic Schur correction may be discarded. Thus the full quartic Schur form can have at most one nonpositive direction at each even weight in this range.

## Surviving line

The [line calculation](line/README.md) gives exact endpoint moments, the canonical line norm, its pair-sum Rayleigh quotient, and its coupling to the kernel. The pair-sum Rayleigh quotient tends to two, while the coupling tends to zero. Consequently the odd scalar bound \(A\le14/9\) cannot cover this even line.

The [completed parameter-seven theorem](../q7-even-sector/theorem.md) retains sector information beyond this scalar pair estimate and combines an analytic tail from even weight 68 with exact finite certificates. The present note supplies the compression and kernel component; its estimates alone do not establish the full quartic sign, and no infinite-range claim is inferred from finite values.
