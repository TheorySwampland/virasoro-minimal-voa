# All-weight positivity through filtration degree three

**Status: complete analytic argument, not independently reviewed.** The proof applies to every odd $q\geq5$ and every weight. It is independent of the finite determinant and coefficient experiments. It proves the specified proposition through filtration degree $p=3$; the general statement for $p\geq4$ remains unresolved.

## Theorem

Let $V_q=L(c_q,0)$, $c_q=13-12/q-3q$, with the filtration and two-point form prescribed in the research input. For every odd $q\geq5$, every $h\geq0$, and every $0\leq p\leq3$, the restriction of $B_h$ to $G_pV_q\cap V_{q,h}$ is nondegenerate. Its orthogonal layer $W_{p,h}$ has sign $(-1)^p$.

Thus the corrected Hermitian form is positive definite on $G_3V_q\cap V_{q,h}$, with the splitting induced by its first four filtration steps.

## Reduction

The [form-reduction argument](../form/form-reduction.md) identifies the filtered inertia of the prescribed $B_h$ with that of the ordinary contravariant form $S$. The [length-two theorem](../form/length-two.md) already proves the result for $p\leq2$.

Work first in the universal vacuum module, and use its compatible decomposition into global-$\mathfrak{sl}_2$ quasiprimary translation towers. Every descendant multiplier is positive. It is therefore enough to prove the required cubic sign on the new quasiprimary layer at each weight and to identify any restricted kernel with genuine singular-ideal vectors.

The associated length-graded one-particle space is the positive global lowest-weight module $D_2$. The leading cubic oscillator form identifies the degree-three quasiprimary symbol space at weight $h=6+N$ with

$$
\mathcal Q_N\subset\operatorname{Sym}^3D_2.
$$

The normalization below makes that oscillator form the identity. There is no cubic quasiprimary for $N=1$.

## Cubic form identity

The [coherent-kernel lemma](../triple-form/cumulant.md) proves the following identities by formal algebra. The coherent vacuum kernel is $K_c=\exp(cF)$; a real, $c$-independent, weight-preserving triangular coordinate change removes all mixed terms of bidegree $(1,k)$ and $(k,1)$ for $k\geq2$. This gives equivariant lifts of the associated length-graded spaces and cubic Gram block

$$
S_3(c)=c^3I+c^2\mathcal R+c\mathcal C,
\qquad
\mathcal R=\sum_{i<j}r(\mathcal C_{ij}),
$$

where $\mathcal C_{ij}$ is the pair global Casimir and

$$
r(x)=\frac{288(x-1)}{x(x-2)(x-6)}.
$$

Here $\mathcal C$ denotes an otherwise uncontrolled connected cubic coefficient; it is not a pair Casimir. Its precise formula will not be needed.

At even weight, the lower degree-two quasiprimary is a line with Gram form $c(c+r_h)$ after positive normalization, and its cross block with the cubic space is $cm$. Consequently the cubic Schur complement divided by $c$ is

$$
\mathcal F_h(c)=c^2I+c\mathcal R+\mathcal C-
\frac{m^*m}{c+r_h}.
$$

At odd weight the lower line and the last term are absent. The known scalar satisfies $0<r_h\leq29/70$ for every even $h\geq6$.

Ordinary unitarity at $c=1$ supplies the missing bound on the connected coefficient. Explicitly, the Sugawara Virasoro action in the positive one-boson Fock space pulls back to the normalized universal vacuum contravariant form at $c=1$. Thus its restriction to the same $c$-independent cubic lifts is positive semidefinite:

$$
I+\mathcal R+\mathcal C=S_3(1)\succeq0.
$$

For $c=-t<0$, $t>r_h$, the Schur correction has positive sign. Therefore

$$
\begin{aligned}
\mathcal F_h(-t)
&=t^2I-t\mathcal R+\mathcal C+\frac{m^*m}{t-r_h}\\
&\succeq(t+1)\bigl[(t-1)I-\mathcal R\bigr].
\end{aligned}
$$

The same inequality holds at odd weight without the rank-one term. It remains valid after restriction to any subspace; no invariance under $\mathcal R$ is required.

## Pair bound

The [pair-channel argument](racah/README.md) proves two bounds valid at every weight. On a symmetric pair, the lowest channels have weights $4,6,8,\ldots$, with

$$
r_4=\frac{22}{5},\qquad r_6=\frac{29}{70},
$$

and the eigenvalues decrease thereafter. If $P_{ij}$ projects onto the lowest weight-four pair channel, then

$$
r(\mathcal C_{ij})\preceq
\frac{29}{70}I+
\left(\frac{22}{5}-\frac{29}{70}\right)P_{ij}
$$

as a quadratic-form inequality on fully symmetric vectors.

On $\mathcal Q_N$, the sum of the three projectors has rank one and nonzero eigenvalue

$$
\lambda_N=1+2(-1)^N\frac{(4)_N}{(8)_N}.
$$

The recoupling factor follows from the explicit lowest-pair embedding and diagonal restriction, as derived in the cited note. For $N\geq2$, $0<\lambda_N\leq14/9$. It follows that

$$
\mathcal R\preceq\frac{521}{70}I
\qquad(N\geq2).
$$

Let $e_N$ span this symmetric lowest-pair line. If $u\perp e_N$ in the oscillator metric, all three projector quadratic forms vanish, and hence

$$
\langle u,\mathcal R u\rangle\leq
\frac{87}{70}\|u\|^2.
$$

## Case $q\geq7$

For odd $q\geq7$, set $t=-c_q\geq68/7$. At every $h\geq8$, the comparison and global pair bound give

$$
\mathcal F_h(-t)\succeq
(t+1)\left(t-1-\frac{521}{70}\right)I,
\qquad
t-1-\frac{521}{70}\geq\frac{89}{70}>0.
$$

Thus the universal cubic Schur form has the required negative sign and is nondegenerate at all these weights. Its intersection with the full Shapovalov radical is zero, so it embeds without further relations in the simple quotient.

## Yang–Lee charge

At $q=5$, write $b=22/5$. The singular vector

$$
v_4=L_{-2}^2\Omega-\frac35L_{-4}\Omega
$$

has leading pair symbol $T\odot T$, the lowest weight-four pair state. For $h=6+N$, take the quasiprimary projection of $L_{-(N+2)}v_4$. Its cubic leading symbol belongs to the symmetric lowest-pair line $e_N$; the unique global lowest channel of $D_4\otimes D_2$ and subsequent symmetrization establish this identification. It is nonzero for $N=0$ and every $N\geq2$, because $\lambda_N>0$. Equivalently, modulo translation its leading class is a nonzero multiple of the power sum $x_1^N+x_2^N+x_3^N$ in the quotient by $x_1+x_2+x_3$.

The projected vector lies in the full singular ideal. At $h\geq6$, the lower degree-two quasiprimary form is nondegenerate, so the cubic Schur form annihilates its leading symbol:

$$
\mathcal F_h(-b)e_N=0.
$$

On the oscillator-orthogonal complement, the sharper pair bound and the ordinary-unitarity comparison imply

$$
\mathcal F_h(-b)|_{e_N^\perp}\succeq
\frac{27}{5}\left(\frac{17}{5}-\frac{87}{70}\right)I
=\frac{4077}{350}I>0.
$$

Since the full Hermitian form annihilates $e_N$, it has zero cross terms between that line and its complement. Its entire kernel is therefore the exhibited genuine radical line. Removing it leaves the required negative cubic Schur form in the simple VOA. This proves every $h\geq8$ at $q=5$.

## Exceptional low weight

The new cubic quasiprimary space at weight six is one-dimensional. A direct commutator calculation in the basis

$$
x_6=L_{-4}L_{-2}\Omega-\frac58L_{-3}^2\Omega+\frac5{14}L_{-6}\Omega,
\qquad
y_6=L_{-2}^3\Omega-\frac98L_{-3}^2\Omega-\frac3{14}L_{-6}\Omega
$$

gives the quasiprimary Gram matrix

$$
\begin{pmatrix}
\frac{45}{8}c^2+\frac{261}{112}c &
\frac{81}{8}c^2+\frac{1809}{112}c\\
\frac{81}{8}c^2+\frac{1809}{112}c &
\frac34c^3+\frac{225}{8}c^2+\frac{8205}{112}c
\end{pmatrix}.
$$

The Schur norm after removing $x_6$ is

$$
\frac34\,
\frac{c(c-1/2)(c+68/7)(c+22/5)}{c+29/70}.
$$

It is negative for $c<-68/7$ and vanishes at $c=-68/7,-22/5$. At $q=5$ the null line comes from $v_4$ as above. At $q=7$ it is the singular vector

$$
v_6=L_{-2}^3\Omega-\frac{11}{7}L_{-4}L_{-2}\Omega
-\frac17L_{-3}^2\Omega-\frac{38}{49}L_{-6}\Omega.
$$

The positive Virasoro modes annihilate this displayed vector at $c=-68/7$, as follows directly from the commutator. Thus the entire restricted kernel in both boundary cases lies in the full radical. Weight seven has no new cubic quasiprimary. Below weight six there is no new cubic layer.

## Quotient and two-point form

The quasiprimary argument determines every restricted kernel through length three: at $q=5$ these are the weight-four singular tower and the cubic singular-ideal towers just described; at $q=7$ the additional cubic kernel is the weight-six singular tower; the remaining quasiprimary restrictions are nondegenerate. All identified kernels lie in the full contravariant radical. Conversely, the intersection with the full radical is contained in the restricted kernel. They are therefore exactly the kernels removed on passage to the simple VOA.

Positive translation multipliers preserve all layer signs. Combining this with the length-two theorem gives nondegeneracy of every prescribed $G_p\cap V_{q,h}$ for $p\leq3$ and the signs $(-1)^p$. The filtered inertia equivalence then transfers the result to the problem's form $B_h$, completing the theorem.

The proof does not control degree-four or higher orthogonal layers. Its use of $c=1$ positivity is especially effective at degree three because the normalized cubic Schur form is quadratic in $c$ apart from a rank-one rational correction of favorable sign at negative charge.
