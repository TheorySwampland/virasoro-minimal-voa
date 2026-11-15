# Quotient feature contraction

Status: there is an exact Gaussian feature construction on the true filtered quotient that removes singular vectors before asking for a contraction. Its positive feature map is injective, with an explicit lower bound relative to the exterior reference, without assuming positivity of the current layer. The desired stronger comparison is then equivalent to one explicit Hilbert-space contraction inequality. That inequality is not automatic: ordinary conditional-variance monotonicity and fractional powers of the exterior reference both have precise obstructions below. No new numerical test or all-length comparison theorem is asserted.

## Reference normalization

Write \(q=2m+3\), \(a=-c_q/2\), and

\[
\gamma=\frac{a}{m}=\frac{-c_q}{2m}=3-\frac4q.
\]

The notation distinguishes the determinant exponent \(a\) from the tangent-matching reference scale \(\gamma\). The target is

\[
H_{q,p,h}\succeq R_{p,h},\qquad
R_{p,h}=\gamma^pQ_{m,p,h}.
\tag{1}
\]

The [exterior reference](../../cluster-resummation/exterior/README.md) supplies a canonical positive factor \(U\) with \(R=U^*U\) on the associated-graded quotient. On the universal top-symbol space its kernel is exactly the leading ideal \((I_m)_{p,h}\).

## Finite-weight Gaussian setup

Fix \(p,h\). Let \(\mathscr U_p\) denote the universal vacuum subspace of length at most \(p\) and weight \(h\), and let \(\mathscr R\) be the full Shapovalov radical at weight \(h\). Define

\[
\mathscr R_p=\mathscr R\cap\mathscr U_p,
\qquad \mathscr R_- =\mathscr R\cap\mathscr U_{p-1}.
\]

The exact determinant expansion gives a finite-dimensional feature map, after truncation to this conformal weight,

\[
T:\mathscr U_p\longrightarrow\mathscr K,
\qquad S(u,v)=\langle Tu,JTv\rangle,
\]

where \(\mathscr K\) has an ordinary positive Hilbert norm and \(J\) is a self-adjoint involution. The magnitudes of the nonzero Schur-channel coefficients are absorbed into \(T\). At the minimal charges those coefficients are nonzero, as proved in the [Cartan-channel note](../../cluster-resummation/schur/README.md).

The only induction assumption used here is that the already treated lower-filtration quotient has nondegenerate form. Thus one may choose a complement

\[
\mathscr U_{p-1}=L\oplus\mathscr R_-
\]

such that \(S|_L\) is nondegenerate. One must not invert the universal lower block: it is generally singular at the minimal charge. No positivity or nondegeneracy of the new layer is assumed.

For this fixed layer use \(J_p=(-1)^pJ\), so its desired corrected form is the \(J_p\) form of the residual features. Let

\[
N=T(\mathscr R_p).
\]

Since \(\mathscr R\) is the full radical, \(N\) is totally isotropic and is \(J_p\)-orthogonal to every feature in \(T(\mathscr U_p)\). It includes the lower null features as well as those with a new leading symbol.

## Exact removal of the null graph

Here is a finite-dimensional lemma that applies without any positivity assumption on the restricted form. Split

\[
\mathscr K=\mathscr K_+\oplus\mathscr K_-,\qquad
J_p=I\oplus(-I),
\]

and denote the corresponding projections by \(P_+,P_-\). Put \(N_\pm=P_\pm N\). Total isotropy gives

\[
\langle P_+n,P_+n'\rangle
=\langle P_-n,P_-n'\rangle\qquad(n,n'\in N).
\]

Therefore

\[
V_N:N_+\longrightarrow N_-,\qquad
V_N(P_+n)=P_-n
\]

is a well-defined onto isometry. If \(P_+n=0\), isotropy forces \(P_-n=0\), which proves well-definedness. Thus \(N\) is the graph of an isometry between its positive and negative projections.

For every \(x\in N^{\perp_{J_p}}\), orthogonality to this graph implies

\[
P_{N_-}P_-x=V_NP_{N_+}P_+x,
\tag{2}
\]

where \(P_{N_\pm}\) are ordinary Hilbert orthogonal projections. Define

\[
\Pi=(I-P_{N_+})\oplus(I-P_{N_-}).
\]

The two removed Gram contributions in (2) agree, so

\[
\langle x,J_py\rangle
=\langle\Pi x,J_p\Pi y\rangle
\qquad(x,y\in N^{\perp_{J_p}}).
\tag{3}
\]

Also

\[
\ker\bigl(\Pi|_{N^{\perp_{J_p}}}\bigr)=N.
\]

Indeed a vector killed by \(\Pi\) has its two components in \(N_+,N_-\), and (2) then makes it a vector of the null graph itself.

Apply this to \(T(\mathscr U_p)\). The new map \(\overline T=\Pi T\) has the same form as \(T\) and annihilates \(\mathscr R_p\). Its kernel on \(\mathscr U_p\) is exactly \(\mathscr R_p\): if \(\overline Tu=0\), then \(Tu\in N\), so \(T(u-r)=0\) for some \(r\in\mathscr R_p\), and the full Gaussian identity implies \(u-r\in\mathscr R\). Thus \(\overline T\) is an injective feature realization of the actual quotient, even if the current filtered restriction were to acquire an additional radical.

The removal can mix matrix degrees and Schur channels. It is therefore a cancellation of the actual singular-vector graph, not the partition truncation excluded by the Cartan obstruction. It uses actual null-vector data; the exterior reference by itself does not determine the projections \(P_{N_\pm}\).

## Lower-filtration elimination

After null removal, set

\[
A=\overline T_L^*J_p\overline T_L,
\qquad
\mathcal P_L=\overline T_LA^{-1}\overline T_L^*J_p.
\]

The matrix \(A\) is invertible by the lower-quotient induction hypothesis. The operator \(\mathcal P_L\) is the \(J_p\)-orthogonal projection onto \(\overline T(L)\).

Let \(E\) be the universal length-\(p\) symbol space at weight \(h\), and choose any PBW or Bochner section \(v:E\to\mathscr U_p\). Define

\[
X=(I-\mathcal P_L)\overline T v.
\tag{4}
\]

Classical freeness identifies the kernel of the map from \(E\) to the actual associated-graded quotient with \((I_m)_{p,h}\). If \(e\in(I_m)_{p,h}\), then

\[
v(e)=r+\ell,\qquad r\in\mathscr R_p,\quad\ell\in L,
\]

after absorbing a possible lower null vector into \(r\). Formula (4) therefore gives \(X(e)=0\). Conversely \(X(e)=0\) implies \(\overline T(v(e)-\ell)=0\) for some \(\ell\in L\), so \(e\in(I_m)_{p,h}\). Thus \(X\) descends injectively to the true FNO quotient. Changes of the section by a lower vector are killed by \(I-\mathcal P_L\), and changes by a null vector are killed by \(\overline T\).

Equivalently, one may first project with the original lower complement \(T(L)\) and then apply \(\Pi\). Formula (3) shows the two procedures agree. This explains why the final residual features are independent of the choice of lower representatives modulo their null space.

Writing

\[
F_+=P_+X,\qquad F_-=P_-X,
\]

the actual corrected Schur form is exactly

\[
\boxed{\qquad H_{q,p,h}=F_+^*F_+-F_-^*F_-.\qquad}
\tag{5}
\]

No positivity of \(H_{q,p,h}\) was used to construct these maps.

## Positive feature lower bound

The reference at integer exponent \(m\) is supported exactly on symmetric-matrix partitions with \(\mu_1\le m\). On those channels its coefficient is

\[
c_\mu(m)=\prod_{(i,j)\in\mu}
\left(m+\frac{i-1}{2}-(j-1)\right)>0.
\]

Their joint tangent degree-\(p\) map has kernel exactly \((I_m)_{p,h}\), because the positive sum of their Gram forms is \(Q_{m,p,h}\). At the actual parameter \(a=m\gamma>m\), each of these same channels has positive corrected coefficient \(c_\mu(a)\).

Every singular vector in \(\mathscr R_p\) has zero top matrix-degree-\(p\) component in all reference channels. For a singular vector of length exactly \(p\), this follows because its leading symbol belongs to \(I_m\); a shorter vector has no matrix-degree-\(p\) component at all. Hence \(N_+\) is Hilbert-orthogonal to the entire top reference-channel space. The projection \(\Pi\) leaves the components in that space unchanged. The lower feature space \(\overline T(L)\) also has zero projection there, since it did before null removal and null removal preserves that projection. Thus the lower Krein projection leaves those components unchanged as well.

It follows that the reference-channel part of \(F_+\) is precisely the original top tangent map, with actual positive coefficients. In particular \(F_+\) is injective on the genuine FNO quotient, independently of the sign of \(H\).

There is a quantitative version. A box with content \(b=(i-1)/2-(j-1)\) contributes the actual-to-scaled-reference ratio

\[
r(b)=\frac{a+b}{\gamma(m+b)},\qquad
r'(b)=\frac{m-a}{\gamma(m+b)^2}<0.
\]

For the \(k\)th box in row order, \(b\le(k-1)/2\). Also \(m+b\ge1\) on every reference-supported partition. Therefore

\[
\frac{c_\mu(a)}{\gamma^pc_\mu(m)}
\ge\prod_{k=1}^p\frac{a+(k-1)/2}{\gamma(m+(k-1)/2)}
=\kappa_{m,p},
\qquad
\kappa_{m,p}=\frac{(2a)_p}{\gamma^p(2m)_p}>0.
\]

The vertical partition attains this coefficient minimum. Summing the preserved positive channel norms gives

\[
\boxed{\qquad
B:=F_+^*F_+\succeq\kappa_{m,p}R>0,
\qquad
B^{-1}\preceq\kappa_{m,p}^{-1}R^{-1}.
\qquad}
\tag{5a}
\]

These bounds are uniform in conformal weight. They require only the already stated lower-quotient nondegeneracy assumption. They do not yet control the negative feature map. For \(p\ge2\), \(\kappa_{m,p}<1\), consistently with the vertical-channel deficit discussed below.

## One contraction equivalent to the reference comparison

On the FNO quotient stack the negative feature map and the reference map:

\[
Y=\begin{pmatrix}F_-\\U\end{pmatrix}.
\]

Then the following are equivalent:

\[
H_{q,p,h}\succeq\gamma^pQ_{m,p,h};
\]

\[
Y^*Y\preceq F_+^*F_+;
\]

\[
\boxed{\qquad
Y=CF_+\quad\text{for a Hilbert-space contraction }\|C\|\le1.
\qquad}
\tag{6}
\]

The finite-dimensional proof is immediate and does not assume the conclusion. Under the middle inequality, define \(C(F_+e)=Ye\) on \(\operatorname{ran}F_+\). It is well defined because \(F_+e=0\) forces \(Ye=0\), and the same inequality bounds its norm by one. Extend by zero on the orthogonal complement. The reverse implication follows by taking norms. This is the majorization form of [Douglas's factorization theorem, Theorem 1](https://www.ams.org/proc/1966-017-02/S0002-9939-1966-0203464-1/S0002-9939-1966-0203464-1.pdf).

By (5a), \(B=F_+^*F_+\) is already positive definite before the comparison is proved. The least-norm factorization candidate is therefore always well defined:

\[
C_0=YB^{-1}F_+^*,\qquad
\|C_0\|^2=
\left\|B^{-1/2}(F_-^*F_-+\gamma^pQ)B^{-1/2}\right\|.
\tag{7}
\]

Consequently the unknown estimate is precisely that the operator in (7) is at most the identity. The Douglas theorem reformulates this estimate; it does not prove it from positivity of \(Q\).

A non-strict contraction in (6) is enough to prove the desired new-layer nondegeneracy and positivity, since it gives \(H\succeq\gamma^pQ>0\). Requiring \(\|C\|<1\) would assert the stronger strict reference gap. Without null-graph removal, every nonzero singular feature forces an isometric positive-to-negative component, so a strict contraction on the unreduced universal features would be impossible even when the quotient is positive.

One may also write the comparison as a positive Schur-complement condition:

\[
\begin{pmatrix}B&Y^*\\Y&I\end{pmatrix}\succeq0
\quad\Longleftrightarrow\quad H-\gamma^pQ\succeq0.
\]

This block is not automatically a positive Gaussian Gram matrix. Proving its positivity is exactly the missing contraction bound.

## Weaker negative-feature criterion

The known lower bound (5a) also supplies a sufficient condition for graded positivity that is weaker than the full reference comparison. If, for some \(\theta<1\),

\[
F_-^*F_-\preceq\theta\kappa_{m,p}R,
\]

then

\[
\boxed{\qquad
H\succeq(1-\theta)\kappa_{m,p}R>0.
\qquad}
\tag{7a}
\]

No all-degree estimate of this kind is established here.

There is an exact Hilbert variational formula available for estimating the reduced negative map. Let \(X_0\) be the residual obtained from the original feature map by Krein projection off the nondegenerate lower complement \(T(L)\), before applying \(\Pi\). The equivalence of the two projection orders above gives

\[
F_-e=(I-P_{N_-})P_-X_0e.
\]

Since \(P_-:N\to N_-\) is onto,

\[
\boxed{\qquad
\|F_-e\|^2
=\inf_{n\in N}\|P_-(X_0e-n)\|^2.
\qquad}
\tag{7b}
\]

This is a genuine Hilbert-space distance to the negative projection of the actual singular subspace. It permits optimizing representatives by actual null vectors before bounding the negative sector. It does not treat the indefinite lower-filtration Schur complement as a minimum; the latter inference fails for the reasons below.

## Obstruction to conditional variance

Krein orthogonal projection is not a Hilbert contraction. For example, with \(J=\operatorname{diag}(1,-1)\) and a lower feature line generated by \((1,t)\), \(0<t<1\), its Hilbert operator norm is

\[
\|\mathcal P_L\|=\frac{1+t^2}{1-t^2},
\]

which is unbounded although the lower form remains nondegenerate. The Schur complement is a stationary value of an indefinite quadratic form in the lower correction; it is not generally a minimum or a conditional variance.

In a lower filtration-orthogonal basis, the parity-corrected Schur formula has the pattern

\[
H_p=(-1)^pD-
\sum_{r<p}(-1)^{p+r}B_r^*H_r^{-1}B_r.
\tag{8}
\]

Opposite-parity lower layers add positive terms, while same-parity lower layers subtract them. Therefore positive lower reference metrics do not give a monotone lower bound after elimination.

Even in ordinary positive linear algebra, a raw-block lower bound does not survive uncorrected. With reference \(R=1\), the block

\[
\begin{pmatrix}1&b\\b&1\end{pmatrix},\qquad0<|b|<1,
\]

has positive full form and raw upper block equal to the reference, but its Schur complement is \(1-b^2<1\). This is a counterexample to that inference, not a Virasoro counterexample. An argument using a positive continued fraction or iterated conditional variance would need extra identities controlling all such cross terms.

## Deficit in a positive shared channel

There is an obstruction even to comparing the positive channels label by label. For the vertical partition \(\mu=(1^p)\), the parity-corrected symmetric-matrix coefficient is

\[
c_{(1^p)}(a)=\prod_{i=0}^{p-1}\left(a+\frac i2\right)
=2^{-p}(2a)_p>0.
\]

The scaled exterior reference requests the coefficient \(\gamma^p2^{-p}(2m)_p\) on this same channel. Since \(a=m\gamma\) and \(\gamma>1\),

\[
\frac{\gamma^pc_{(1^p)}(m)}{c_{(1^p)}(a)}
=\prod_{i=0}^{p-1}\frac{2a+\gamma i}{2a+i}>1
\qquad(p\ge2).
\tag{9}
\]

Indeed the factor at \(i=0\) is one and every subsequent factor is strictly greater than one. At fixed \(m,a\),

\[
\frac{\gamma^p(2m)_p}{(2a)_p}
\sim\frac{\Gamma(2a)}{\Gamma(2m)}\,
\gamma^p p^{-2(a-m)}.
\]

The desired coefficient therefore exceeds the actual coefficient by an exponentially growing relative factor. At \(m=1\), the linear exterior reference has only the vertical partition in each degree, so this is directly the surviving reference channel. This does not contradict the known pair comparison: other actual channels, nonlinear features, and lower-filtration elimination supply the compensation. It proves that the reference factor \(U\) cannot simply be identified with the same-label actual positive feature carrying a larger coefficient. The contraction in (6) must combine channels and the null reduction, rather than compare their coefficients individually.

## Obstruction to fractional reference powers

The positive exterior kernel is

\[
\widehat K_m(y,w)=\det(I+P(y)P(w)^*)^m.
\]

Raising it to the tangent-matching exponent \(\gamma=a/m\) gives the tempting linear kernel \(\det(I+PP^*)^a\). It fails in two exact ways. Set every coherent coordinate to zero except \(y_2\). Then \(P\) has the single entry \(P_{11}=-y_2\), so this restriction is

\[
(1+y_2\overline w_2)^a.
\]

The exterior reference annihilates the leading relation \(E_2^{m+1}\), while the fractional-power kernel assigns it a nonzero coefficient \(\binom a{m+1}\). Therefore this operation does not descend to the reference quotient \(R/I_m\). Moreover the coefficient at degree \(\lfloor a\rfloor+2\) is negative, so the fractional-power kernel is not positive definite even on this one-dimensional coherent curve. For a rotationally invariant holomorphic kernel, positivity forces every diagonal Taylor coefficient to be nonnegative.

The actual Virasoro kernel uses nonlinear \(Z\), and its singular relation contains lower-filtration terms. The null cancellation and lower-layer Schur elimination restore the correct leading ideal only after those terms are included. Fractional powering of the linear reference cannot replace that operation.

## Remaining requirement

The exact construction above supplies quotient-defined positive and negative Gaussian features, proves positive-feature injectivity with the explicit bound (5a), and gives a single normalized operator whose bound would prove the stronger comparison. It also identifies the required order of operations: retain the actual singular-vector graph, remove its balanced positive and negative features, eliminate the lower quotient, and then compare the surviving negative-plus-reference map with the positive map.

What remains is a uniform proof that (7) is at most one, an explicit contraction in (6), or the weaker negative-sector bound (7a). The actual singular ideal can now be used through the valid variational formula (7b). No conditional-variance principle or determinant-power identity supplies these estimates automatically. The construction is an exact reformulation and null cancellation mechanism with a positive-feature anchor, not an all-degree positivity theorem.
