# Parameter seven odd quartic proof

**Status: all-weight argument with exact finite certificates, not independently reviewed.** The proposed mixed-spin bound \(K_z+K_w\preceq5I/18\) holds at every odd degree. It proves positivity of the degree-four orthogonal layer in \(V_7\) at every odd quasiprimary weight. Together with the earlier parameter cases, this completes the odd-quasiprimary quartic argument for every odd \(q\ge5\). It does not establish the even-quasiprimary quartic case at \(q=7\).

## Recoupling theorem

On the clustered odd symbol space \(\mathcal C_N\) defined in [the exact pair reduction](../odd-quartic-gap/pair/README.md),

\[
A=\sum_{i<j}P_{ij}\preceq\frac{14}{9}I.
\]

Equivalently, on its mixed-spin pair image,

\[
K_z+K_w\preceq\frac5{18}I.
\]

The first nonzero clustered odd excitation is \(N=7\). In a Racah channel basis, \(K_z\) has eigenvalues \(R_j=(-1)^j(4)_j/(8)_j\), and the symmetry swapping the two \(D_2\) factors is a unitary involution \(J\). The hard-core condition removes channels zero and one. At the proposed bound \(\lambda=5/18\), only channel two contributes negatively to \(\lambda I-K_z-K_w\).

The second row of \(Jv=v\) controls that channel by weighted Cauchy–Schwarz. Its sufficient scalar inequality is

\[
\sum_{j=3}^{N}\frac{|J_{2j}|^2}{\lambda-2R_j}
\le\frac{(1-J_{22})^2}{\lambda}.
\]

The exact overlap formula makes the first signed moment and second positive moment of this row finite polynomial sums. Keep channels three through five exactly, and expand the remaining resolvent as

\[
\frac1{\lambda-2R_j}
=\frac1\lambda+\frac{2R_j}{\lambda^2}
+\frac{4R_j^2}{\lambda^2(\lambda-2R_j)}.
\]

For \(j\ge6\), its last denominator is at least \(\delta_6=463/2574\). Euler-polynomial summation evaluates the signed moment and Faulhaber summation evaluates the positive moment. The resulting rational inequality has a positive denominator and a numerator with strictly positive coefficients after writing \(N=2m+1\) and \(m=u+14\). This proves every odd \(N\ge29\).

For \(N=7,9,\ldots,27\), the exact clustered polynomial basis gives strictly positive rational LDL pivots for the target form. Thus every odd degree is covered, without floating-point eigenvalue inference. The channel construction and finite certificate are in [the Racah argument](racah/README.md); the analytic tail is in [the kernel argument](kernel/sharp.md).

## Quartic consequence

At \(t=-c_7=68/7\), the [combined anchor estimate](../odd-quartic-gap/exterior/analytic.md) has \(\gamma(t)=284/15\). The proved pair bound implies

\[
\mathcal R_4\preceq\frac{304}{35}I,
\qquad
\sum_{i<j}\eta(C_{ij})\preceq\frac{164}{35}I.
\]

Its normalized positivity margin is

\[
6(t-2)\left(t+1-\frac{304}{35}\right)
-\frac{284}{15}\frac{164}{35}
=\frac{19028}{3675}>0.
\]

Multiplying by the anchor factor \(a=t(t+1)/6=850/49\) gives the raw lower bound \(646952/7203\) relative to the normalized oscillator metric. At odd quasiprimary weight there is no quadratic quasiprimary. The cubic restriction in the simple quotient is negative definite by the degree-three theorem, so its Schur subtraction only increases the quartic form. Genuine lower null vectors pair to zero with every state. The established clustered symbol identification therefore gives positivity of the quartic orthogonal layer in \(V_7\). Its global descendants inherit the same sign.

## Scope

The argument uses odd quasiprimary degree twice: two disjoint lowest-pair projectors annihilate the symbol, and the weighted Racah formulas have the specified odd-degree sign. Neither assertion supplies the same estimate on even clustered symbols. A separate even-weight argument must retain the surviving double-pair channel.

Earlier positive-channel relaxations gave the weaker all-weight bounds \(2/7\) and \(9/32\). Their certificates are retained in the Racah directory as intermediate results, but they are not used in the final \(5/18\) proof. The coefficient formula in the kernel note also gives a direct algebraic description of the transfer operator.
