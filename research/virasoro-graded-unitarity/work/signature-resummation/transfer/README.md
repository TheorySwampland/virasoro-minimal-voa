# Endpoint transfer and reflection

This note removes the infinite endpoint sums from the parameter-five Kent recurrence and identifies an exact reflection relating its two one-sided difference operators. The physical boundary connection remains unresolved, so no Kent–FNO identity is asserted. The deductions are new exploration results and await independent review.

## Tail removal

Use \(T_a^\pm\) from the [rational threshold recurrence](../../signature-identity/README.md), and set

\[
q=x^{1/40},\qquad U_a^\pm=q^{a^2}T_a^\pm,
\qquad
V_a^\pm=\sum_{k\ge0}(-1)^kU_{a+20k}^\pm.
\tag{1}
\]

For \(a\ge1\), these series are well defined coefficientwise in \(q\), and

\[
U_a^\pm=V_a^\pm+V_{a+20}^\pm.
\tag{2}
\]

Let \(s(a)\in\{1,2,3,4,5\}\) be determined by \(a+2s(a)\equiv0\pmod5\), and let \(r(a)=1\) for odd \(a\), \(r(a)=2\) for even \(a\). The positive-numerator walls with \(5r-2s=a\) have first endpoint \(a+4s(a)\), while the negative-numerator walls with \(5r-2s=-a\) have first endpoint \(a+10r(a)\). Subsequent endpoints increase by twenty and their crossing signs alternate. Thus the endpoint sums become a single \(V\) term.

Define the two endpoint operators

\[
(R_5^\pm V)_a=\varepsilon_5^\pm(s(a))V_{a+4s(a)},
\qquad
(R_2^\pm V)_a=\varepsilon_2^\pm(a)V_{a+10r(a)},
\tag{3}
\]

where the signs are

\[
\begin{array}{c|rrrrr}
s&1&2&3&4&5\\\hline
\varepsilon_5^+&1&-1&-1&1&1\\
\varepsilon_5^-&1&-1&-1&1&-1
\end{array}
\qquad
\begin{array}{c|rr}
&a\text{ odd}&a\text{ even}\\\hline
\varepsilon_2^+&1&-1\\
\varepsilon_2^-&1&1
\end{array}.
\tag{4}
\]

For \(E_jV_a=V_{a+j}\), put

\[
\begin{aligned}
K_2^+&=I+E_{20}+2R_2^+,&
K_5^+&=I+E_{20}-2R_5^+,\\
K_2^-&=I+E_{20}-2R_2^-,&
K_5^-&=I+E_{20}+2R_5^-.
\end{aligned}
\tag{5}
\]

Subtracting consecutive threshold recurrences gives the finite equations

\[
\boxed{
(K_2^+V^+)_a=q^{-2a-1}(K_5^+V^+)_{a+1},
\qquad
(K_5^-V^-)_a=q^{-2a-1}(K_2^-V^-)_{a+1}.
}
\tag{6}
\]

Every index on either side lies between \(a\) and \(a+21\). To see the subtraction explicitly, write \(A_a\) and \(B_a\) for the sums over walls with numerators \(+a\) and \(-a\). The plus equation uses

\[
T_a^+-T_{a+1}^+=-2(A_{a+1}^++B_a^+),
\]

and the minus equation uses

\[
T_a^--T_{a+1}^-=-2(A_a^-+B_{a+1}^-).
\]

Multiplication by \(q^{a^2}\), followed by (2)–(4), gives (6). The first equations of (6) together with \(T_a^\pm\to1\) recover the original threshold recurrence by telescoping. Without that boundary condition, (6) has additional solutions.

There is also an exact lower boundary value:

\[
T_0^+=T_0^-=B(x),\qquad
B(x)=\prod_{n\ge1}\frac{1-x^n}{1+x^n}.
\tag{6a}
\]

To obtain it, approach the bottom of the Kac spectrum \(h=(c-1)/24\) from below. Below this value no Kac wall occurs, so the signature is its \(h\to-\infty\) oscillator limit \(\prod_{n\ge1}(1+x^n)^{-1}\). Dividing by the partition factor gives \(B\). The walls with zero limiting numerator have labels \((r,s)=(2k,5k)\); their one-sided crossing signs are both \((-1)^k\). Including all these walls in the threshold-zero recurrence gives precisely (6a). The endpoint signs in (4) agree with this convention, so (6) also holds at \(a=0\). This fixes \(V_0^\pm+V_{20}^\pm=B\), not each term separately.

## Reflection factor

Write \(z=E_{10}\). Since a shift by ten preserves all residue signs,

\[
K_2^+=
\begin{cases}
(1+z)^2,&a\text{ odd},\\
1-z^2,&a\text{ even},
\end{cases}
\qquad
K_2^-=
\begin{cases}
(1-z)^2,&a\text{ odd},\\
1-z^2,&a\text{ even}.
\end{cases}
\tag{7}
\]

If \(5\nmid a\), the endpoint reflection \(R_5^\pm\) has square \(E_{20}=z^2\), and its two signs agree. Thus

\[
K_5^+=(I-R_5)^2,
\qquad K_5^-=(I+R_5)^2
\qquad(5\nmid a).
\tag{8}
\]

At \(5\mid a\), both operators reduce instead to \(1-z^2\). These boundary rows are essential; replacing them by an interior square changes the recurrence.

For example, on the five odd residues \(1,3,5,7,9\), the plus \(K_5\) has diagonal \(1+z^2\), except that residue five has diagonal \(1-z^2\). Its nonzero off-diagonal entries are

\[
(1,9):2,\quad(9,1):2z^2,
\qquad
(3,7):-2,\quad(7,3):-2z^2.
\tag{9}
\]

On the even residues \(0,2,4,6,8\), residue zero has diagonal \(1-z^2\); the other diagonal entries are \(1+z^2\). The pair \(2,8\) has off-diagonal entries \(-2z\), and the pair \(4,6\) has entries \(+2z\). Equation (7) allows the even variables to be eliminated, but the resulting odd system still contains five coupled components. A two-dimensional invariant physical component has not yet been identified.

## Exact one-sided intertwining

Extend the finite difference operators to sequences indexed by all integers. Define

\[
g_a=(-1)^{a(a-1)/2+\lceil a/5\rceil},
\qquad
(\mathcal RV)_a=g_aV_{20-a}.
\tag{10}
\]

The integer exponent is understood also for negative \(a\). It satisfies

\[
g_{a+20}=g_a,\qquad g_{a+10}=-g_a,
\qquad
\frac{g_{a+1}}{g_a}=(-1)^{a+\mathbf1_{5\mid a}}.
\tag{11}
\]

Put \(\eta_a=1\) for odd \(a\), \(\eta_a=-1\) for even \(a\), and \(\psi_a=-1\) when \(5\mid a\), \(\psi_a=1\) otherwise. Direct conjugation gives

\[
\mathcal RK_2^+\mathcal R^{-1}
=\eta_aE_{-20}K_2^-,
\qquad
\mathcal RK_5^+\mathcal R^{-1}
=\psi_aE_{-20}K_5^-.
\tag{12}
\]

For the second identity, the interior endpoint map is \(a\mapsto a+4s(a)\). The ratio \(g_{a+4s(a)}/g_a\) is \(-1\) when \(5\nmid a\): the interval of integers \([a,a+4s(a))\) contains an odd number of multiples of five. It is \(+1\) at the boundary, where that interval has length twenty. This supplies the sign difference in (12).

Consequently, if a bilateral sequence \(V\) solves the plus equation of (6), then \(W=\mathcal RV\) solves the minus equation:

\[
(K_5^-W)_a=q^{-2a-1}(K_2^-W)_{a+1}.
\tag{13}
\]

The center \(20-a\) matters. Conjugation reverses the shift, and moving \(E_{20}\) past multiplication by \(q^{2a-1}\) introduces a factor \(q^{40}=x\). The chosen center cancels this factor. The remaining row sign cancels by

\[
\frac{g_{a+1}}{g_a}=\frac{\eta_{a+1}}{\psi_a}.
\]

This proves a symmetry of the exact difference operators, not an identification of their physical half-line solutions. In (1), only \(a\ge0\) is supplied by the threshold series. Reflecting a large positive index requires values at large negative indices, whose continuation and connection data have not been established. A literal identification already fails its normalization at \(a=3\):

\[
V_3^-=q^9(1+O(q)),\qquad
g_3V_{17}^+=q^{289}(1+O(q)).
\tag{13a}
\]

Thus the physical connection must contain an additional contribution; the operator symmetry cannot remove it. Boundary value (6a) supplies one exact normalization for that connection, but does not by itself identify it.

## Failure of a fixed parity fold

The odd residue matrix in (9) has two natural two-dimensional eigenspaces after discarding residue five. Neither is invariant under the full transfer. The failure can be exhibited without computing any signature coefficient.

Group the sequences as

\[
E_n=(V_{10n},V_{10n+2},V_{10n+4},V_{10n+6},V_{10n+8})^t,
\qquad
O_n=(V_{10n+1},V_{10n+3},V_{10n+5},V_{10n+7},V_{10n+9})^t.
\]

Here only the plus solution is used. Let \(Z\) shift \(n\) by one, so it is the previous operator \(z=E_{10}\). Put

\[
D_n=x^{-n/2},\quad
A=\operatorname{diag}(q^{-1},q^{-5},q^{-9},q^{-13},q^{-17}),
\quad
B_0=\operatorname{diag}(q^{-3},q^{-7},q^{-11},q^{-15},q^{-19}),
\]

and let \(C(Z)(e_0,e_2,e_4,e_6,e_8)^t=(e_2,e_4,e_6,e_8,Ze_0)^t\). Denote the odd and even \(K_5^+\) matrices by \(K_O(Z)\) and \(K_E(Z)\), respectively. Equation (6) is exactly

\[
(1-Z^2)E=DAK_O(Z)O,
\qquad
(1+Z)^2O=DB_0C(Z)K_E(Z)E.
\]

Since \(ZD=x^{-1/2}DZ\), eliminating \(E\) gives

\[
(1+Z)^2O=D^2M(Z)O,
\quad
M(Z)=\frac{B_0C(w)K_E(w)AK_O(Z)}{1-w^2},
\qquad w=x^{-1/2}Z.
\tag{13b}
\]

The rescaling from \(Z\) to \(w\) is essential. Equivalently, \(E_{20}D=x^{-1}DE_{20}\), so multiplication operators cannot be moved through a block shift without changing the coefficient.

For \(\sigma\in\{1,-1\}\), take a vector in a proposed fixed reflection-parity plane,

\[
O=(f,g,0,\sigma Zg,-\sigma Zf)^t.
\]

It has \(R_5O=\sigma ZO\) on the nonboundary odd residues and therefore \(K_O(Z)O=(1-\sigma Z)^2O\). Nevertheless the residue-five component of the right side of (13b), before the nonzero factor \(D^2\), is

\[
\boxed{
(M(Z)O)_5=
\sigma q^{-24}Z\frac{1+w^2}{1-w^2}(1-\sigma Z)^2g.
}
\tag{13c}
\]

This is not identically zero, while the residue-five component on the left side is zero. The term comes from the even residue-six row, whose diagonal couples to odd residue seven. Hence simply setting residue five to zero and choosing one \(R_5\) parity does not produce the required two-state transfer.

This excludes that fixed fold only. A staggered or parameter-dependent gauge, an invariant combination of the plus and minus systems, or a connection determinant could still supply the missing reduction. In particular, the physical individual solution has \(V_5^\pm=q^{25}(1+O(q))\), so discarding that component requires a proved cancellation in such a combination.

## Vacuum functional and remaining connection

Let \(N(x)=P(x)^{-1}\operatorname{Sig}_5(x)\) be the numerator in the exact Kent formula. Equation (2) gives

\[
N(x)=\frac{q^{-9}}2
\left[
V_3^++V_{23}^+-V_7^+-V_{27}^+
+V_3^-+V_{23}^-+V_7^-+V_{27}^-
\right].
\tag{14}
\]

The equal prefactors follow from \(xq^{-49}=q^{-9}\). The desired answer is

\[
N(x)=(x)_\infty A_x(x),
\]

which satisfies a two-state shift relation when its argument is varied. Formula (14) selects the \(3,7\) reflection pair, but (6) also couples it to the other residues through the unit index shift. Neither the operator intertwining nor the interior square factors remove those couplings automatically.

The concrete unresolved step is to derive the physical bilateral connection, or an equivalent invariant reduction, that sends (14) to that two-state determinant. It must retain the boundary rows at multiples of two and five, and it must establish the normalization from \(T_a^\pm\to1\). Without these steps, a formal folding of the reflection operators does not prove the character identity.
