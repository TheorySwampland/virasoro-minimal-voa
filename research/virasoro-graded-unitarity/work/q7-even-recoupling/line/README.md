# Even clustered pair line

**Status: exact compression and moment formulas, with an analytic tail bound; not independently reviewed.** On the actual even \(q=7\) clustered four-particle symbol space, the pair sum has a distinguished surviving double-pair line. It cannot be bounded uniformly by the odd-sector constant. The formulas below isolate that line and prove

\[
A_{\mathcal C}\preceq
\left(2+\frac{1413}{32}R_N\right)I
\quad\text{for even }N\ge22,
\qquad
R_N=\frac{197568000H_{N+1}}{\prod_{j=4}^{11}(N+j)}.
\tag{1}
\]

In particular \(A_{\mathcal C}\prec(2+1/1000)I\) for even \(N\ge50\), corresponding to quasiprimary weight \(h=N+8\ge58\). This component result concerns the pair operator; by itself it does not prove even quartic Virasoro positivity. The subsequent [parameter-seven theorem](../../q7-even-sector/theorem.md) supplies the full all-weight positivity argument. Degree four is now complete for every allowed model parameter, pending independent review; filtration degree \(p\ge5\) remains.

## Exact cluster compression

Use the notation and endpoint overlaps of [the even pair calculation](../../even-quartic/pair/README.md). The full symmetric quasiprimary space is \(\mathcal H_N\), \(P=P_{12}\), and \(R=P|_{\mathcal H_N}\). On the spectator-symmetric pair range,

\[
A=6R^*R,\qquad T=6RR^*=I+|\psi\rangle\langle\psi|+4K.
\]

Here \(\psi\) is the unit double-pair state, \(\phi\) the unit \(123|4\) triple-ground state, \(J=(I+(34))/2\), and

\[
u=J\phi,\quad b=\langle\psi,\phi\rangle=\sqrt{s},\quad
s=\frac{(4)_N}{(12)_N},\quad
\|u\|^2=\frac{1+s}{2},\quad
Tu=3u+3b\psi.
\]

Let \(g=P_{\rm sym}\phi\). The true \(q=7\) cluster space is \(\mathcal C_N=\mathcal H_N\cap g^\perp\): on fully symmetric vectors, orthogonality to this one line is equivalent to vanishing of every lowest-triple projection. Put \(P_{\mathcal C}=I-|g\rangle\langle g|/\|g\|^2\) on \(\mathcal H_N\). Directly from the displayed identities,

\[
Rg=\frac{u+b\psi}{2},\qquad
\|g\|^2=\frac{1+3s}{4}.
\]

Consequently the compressed pair sum

\[
A_{\mathcal C}=P_{\mathcal C}AP_{\mathcal C}|_{\mathcal C_N}
\]

has the same nonzero spectrum as

\[
\boxed{\quad
T_{\mathcal C}=6RP_{\mathcal C}R^*
=T-\frac6{1+3s}|u+b\psi\rangle\langle u+b\psi|.
\quad}
\tag{2}
\]

In particular \(T_{\mathcal C}u=0\). Formula (2) is the Schur complement of \(T\) along its \(u\) line, extended by zero on that line. It includes the necessary rank-one correction, rather than only an orthogonal compression of the pair-range operator.

## Endpoint moment

Set

\[
m=\langle\psi,K\psi\rangle,\qquad \nu=\|K\psi\|^2.
\]

At even \(N\), \(K\psi=K_0\psi\) exactly. To see this, write \(K_0=P(23)P\). The double-pair state is invariant under \((13)(24)\), since that permutation exchanges its two \(D_4\) blocks and \(N\) is even. Thus

\[
(34)(23)\psi=(12)(23)\psi,
\]

and applying \(P\) shows that \(K_0\psi\) is spectator-symmetric. This removes the loss from the estimate \(\|K\psi\|\le\|K_0\psi\|\).

Using the endpoint weights from the cited calculation,

\[
r_n=(-1)^n\frac{(4)_n}{(8)_n},
\]

\[
w_{n,N}=\frac{140N!}{(N+14)!}(2n+11)(n+1)_3(n+8)_3
(N-n+1)_3(N+n+12)_3,
\]

the moments are exactly

\[
m=\sum_{n=0}^Nr_nw_{n,N},\qquad
\nu=\sum_{n=0}^Nr_n^2w_{n,N}.
\tag{3}
\]

The first moment has the simple closed form

\[
\boxed{\quad
m=\frac{1411200}{(N+1)(N+3)(N+5)(N+7)(N+8)(N+10)(N+12)(N+14)}.
\quad}
\tag{4}
\]

Indeed \(m=\langle\psi,(23)\psi\rangle\). Restricting the crossed double-pair polynomial to the original double-pair diagonal identifies this coefficient with \(\mathbb E[(a-b)^N]\), where \(a,b\) are independent \(\operatorname{Beta}(4,4)\) variables. For even \(N\) this is the absolute difference moment. Integrating first over \(b\), and then over \(r=a-b\ge0\), gives

\[
m=39200\int_0^1 r^N\int_0^{1-r}
(b+r)^3(1-b-r)^3b^3(1-b)^3\,db\,dr.
\]

Expansion of the fixed-degree inner polynomial proves (4) by elementary beta integrals. [endpoint.py](endpoint.py) records that exact symbolic identity.

The ratio

\[
\frac ms=\frac{7(N+4)(N+6)(N+9)(N+11)}{33(N+1)(N+3)(N+12)(N+14)}\le1
\tag{5}
\]

is useful below. After clearing the denominator, the difference is

\[
33(N+1)(N+3)(N+12)(N+14)
-7(N+4)(N+6)(N+9)(N+11)
=2N(N+15)(13N^2+195N+482)\ge0.
\]

The second moment in (3) is also explicit at every degree. Partial fractions in \(n\) reduce it to a polynomial sum plus first- and second-order harmonic differences at shifts four through seven. The exact rational coefficients and resulting expression are saved in [endpoint.json](endpoint.json). For a uniform bound, the already proved endpoint estimate gives

\[
0\le\nu\le R_N=\frac{197568000H_{N+1}}{\prod_{j=4}^{11}(N+j)},
\tag{6}
\]

which decreases with \(N\) and is \(O(N^{-8}\log N)\).

## Normalized pair-range line

For \(N>0\), define

\[
e=\frac{u}{\|u\|},\quad
\beta=\langle e,\psi\rangle,\quad
\beta^2=\frac{2s}{1+s},\quad
\gamma^2=1-\beta^2=\frac{1-s}{1+s},\quad
f=\frac{\psi-\beta e}{\gamma}.
\]

Thus \(f\) is the normalized double-pair direction orthogonal to \(u\), in the pair range. Let \(\mathcal E=\{e,f\}^\perp\), and write

\[
T_{\mathcal C}|_{e^\perp}
=\begin{pmatrix}L&\xi^*\\\xi&D\end{pmatrix}
\quad\text{on }\mathbb Cf\oplus\mathcal E.
\]

Its line diagonal and squared coupling are

\[
\boxed{\quad
L=\frac1{\gamma^2}\left(2+4m-\frac{24s}{1+3s}\right),
\quad}
\tag{7}
\]

\[
\boxed{\quad
B:=\|\xi\|^2
=\frac{16}{\gamma^2}\left[
\nu-\beta^2-\frac{(m-\beta^2)^2}{\gamma^2}\right].
\quad}
\tag{8}
\]

For (8), the coupling to \(\mathcal E\) is \(4P_{\mathcal E}K\psi/\gamma\), while

\[
\langle e,K\psi\rangle=\beta,
\qquad \langle f,K\psi\rangle=(m-\beta^2)/\gamma.
\]

In particular \(B\le16\nu/\gamma^2\). Formula (5) also gives an exact upper bound on the line diagonal:

\[
L-2=\frac4{1-s}\left[m(1+s)-\frac{s(5+3s)}{1+3s}\right]
\le-\frac{4s(3s+4)}{1+3s}<0.
\tag{9}
\]

The pair-range line thus has diagonal strictly below two. The normalized line in the original clustered space is different, as described next.

## Actual clustered line and kernel

Put

\[
v_{\mathcal C}=P_{\mathcal C}P_{\rm sym}\psi,
\qquad d=\langle\psi,T_{\mathcal C}\psi\rangle=\gamma^2L.
\]

Then

\[
\|v_{\mathcal C}\|^2=d/6,
\qquad
v_{\mathcal C}=P_{\rm sym}\psi-\frac{4b}{1+3s}g.
\tag{10}
\]

When \(d>0\), its normalized version is \(\widehat v_{\mathcal C}=\sqrt{6/d}\,v_{\mathcal C}\). The subspace \(\mathcal K_N=\mathcal C_N\cap v_{\mathcal C}^{\perp}\) is the actual double-pair restriction kernel inside the clustered space. Its pair-range operator is

\[
T_{\mathcal K}
=T_{\mathcal C}-\frac{|T_{\mathcal C}\psi\rangle\langle T_{\mathcal C}\psi|}{d}
=0\oplus\left(D-\frac{\xi\xi^*}{L}\right).
\tag{11}
\]

It annihilates both \(u\) and \(\psi\). Its range lies in the mixed-spin hard-core space: cluster restriction gives second-order zeros on the two mixed diagonals, and the actual double-pair kernel gives the remaining pair diagonal zero. On this range, its quadratic form is bounded above by the compression of \(I+2(K_z+K_w)\). Thus the [even mixed-spin estimate](../kernel/README.md) gives

\[
0\preceq S:=D-\frac{\xi\xi^*}{L}\preceq a_0I,
\qquad a_0=\frac{703}{450}<\frac{25}{16},\qquad N\ge22.
\tag{12}
\]

The actual line Rayleigh quotient and its coupling \(\zeta\) to \(\mathcal K_N\) are

\[
\boxed{\quad
\rho=\langle\widehat v_{\mathcal C},A_{\mathcal C}\widehat v_{\mathcal C}\rangle
=L+\frac BL,
\qquad
\|\zeta\|^2=\frac{\langle\xi,S\xi\rangle}{L}
\le a_0\frac BL.
\quad}
\tag{13}
\]

For example, these follow by comparing the first three moments of \(T_{\mathcal C}\) on \(f\): they are \(L\), \(L^2+B\), and \(L^3+2LB+\langle\xi,D\xi\rangle\). The Gram correspondence sends the actual normalized line to \(T_{\mathcal C}^{1/2}f/\sqrt L\), which explains why its Rayleigh quotient is \(\rho\), rather than \(L\).

If \(d=0\), the actual line is absent and only the kernel operator remains. In the tail range used below, the explicit lower bound on \(L\) guarantees \(d>0\).

## Uniform consequence

For \(N\ge22\), the earlier endpoint bounds imply \(s<1/45000\), and (7) gives

\[
\frac{1999}{1000}<2-24s\le L<2.
\]

Equations (6), (8), and \(\gamma^{-2}=(1+s)/(1-s)\) give

\[
B<17R_N,\qquad B/L<9R_N,
\qquad \rho\le2+9R_N,
\qquad \|\zeta\|^2\le\frac{225}{16}R_N.
\]

The last bound uses the convenient relaxation \(a_0<25/16\). Since \(\rho-a_0\ge L-a_0>2/5\), the elementary two-block eigenvalue bound yields

\[
\lambda_{\max}(A_{\mathcal C})
\le\rho+\frac{\|\zeta\|^2}{\rho-a_0}
\le2+\frac{1413}{32}R_N,
\]

proving (1). Finally the exact endpoint calculation gives

\[
R_{50}=\frac{14004003155738682347159}{1862480061443728875735770040}
<\frac1{56500},
\]

so monotonicity proves the stated \(2+1/1000\) bound for every larger even degree. The script [endpoint.py](endpoint.py) verifies the beta-difference formula, exact second-moment partial fractions, and this rational endpoint inequality. No increasing-weight Gram scan is used.

For the entire range \(N\ge22\), the same endpoint calculation proves \(R_{22}<1/700\). Hence the useful uniform block constants are

\[
L>\frac{1999}{1000},\qquad
B<\frac1{40},\qquad
\rho<2+\frac{25}{1999},\qquad
\|\zeta\|^2<\frac{703}{35982}<\frac{49}{2500}.
\]

In particular the actual normalized line-to-kernel coupling has norm less than \(7/50\). These constants retain the canonical line normalization in (10)–(13).
