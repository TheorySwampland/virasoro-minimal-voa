# Degree-dependent negative-charge region

**Status: complete analytic argument, not independently reviewed.** For each finite filtration degree $P$, this note gives one explicit central-charge threshold valid at every conformal weight. The threshold depends quadratically on $P$. It does not prove the research proposition at a fixed minimal-model charge for all filtration degrees.

## Theorem

Let $M_c$ be the universal Virasoro vacuum module at real central charge $c$, with normalized contravariant form $S_c$ and the prescribed length filtration. For every integer $P\geq1$,

$$
\boxed{\quad c\leq-8192P^2\quad}
$$

implies the following at every conformal weight: each restriction to $G_rM_c$, $0\leq r\leq P$, is nondegenerate, and its new length-$r$ orthogonal layer has sign $(-1)^r$.

The same conclusion holds in the simple vacuum quotient and for the problem's two-point form. In particular, for every odd $q\geq5$ and every $P$ satisfying

$$
3q-13+\frac{12}{q}\geq8192P^2,
$$

the proposition is proved through filtration degree $P$, at all weights. The already established low-degree theorems are much sharper than this deliberately coarse uniform construction.

## Normal map

Use the real equivariant Bochner coordinates of the [coherent-kernel reduction](../triple-form/cumulant.md) and the [fermion Gaussian kernel](../fermion-anchor/kernel.md). Let $\mathcal H=D_2$ carry its positive oscillator metric, and let $\mathcal W$ be the Hilbert space of symmetric Hilbert–Schmidt matrices with norm $\operatorname{Tr}(ZZ^*)$. The formal Gaussian map has homogeneous parts

$$
Z(x)=\sum_{j\geq1}Z_j(x),
\qquad
Z_j(x)=\frac{L_j(x^{\otimes j})}{\sqrt{j!}},
\qquad
L_j:\operatorname{Sym}^j\mathcal H\longrightarrow\mathcal W.
$$

Here symmetric tensor powers have their ordinary Hilbert tensor norm; their coherent component is $x^{\otimes j}/\sqrt{j!}$. This is equivalent to the oscillator convention with coherent kernel $A^j/j!$ used in the preceding notes.

The [all-degree normal-map estimate](../general-tail/README.md) proves, without a finite-weight prefix,

$$
\|L_1\|^2=2,
\qquad
\|L_j\|^2\leq M_j
\leq2560\,2^{j-1}(j!)^2\quad(j\geq2).
$$

The tangent map $L_1/\sqrt2$ is an isometry. The exact quadratic formula gives the sharper value $\|L_2\|^2=24/5$.

All nonlinear maps land orthogonally to the tangent image. Indeed, $F_{1j}=0$ in Bochner coordinates, while the only term of bidegree $(1,j)$ in

$$
F=-\frac12\log\det(I-Z(x)Z(y)^*)
$$

is $\frac12\operatorname{Tr}(Z_1(x)Z_j(y)^*)$. Thus, putting $\mathcal W_0=L_1\mathcal H$,

$$
L_j(\operatorname{Sym}^j\mathcal H)\subseteq\mathcal W_0^\perp
\qquad(j\geq2).
$$

Define $g_m=\|L_{m+1}\|/\sqrt{2(m+1)!}$. The preceding bounds imply the convenient uniform estimate

$$
g_m^2\leq128^m m!\qquad(m\geq1).
\tag{1}
$$

For $m=1$, use $g_1^2=6/5$. For $m\geq2$, it is enough to check

$$
2560\,2^{m-1}(m+1)\leq128^m.
$$

It holds at $m=2$, and its left side increases by a factor at most $8/3$ at each step, while the right side increases by $128$.

For traceability of the constant $2560$, the general normal-map formula and $d_j\leq(23/9)j!$ give

$$
M_j\leq\frac{4232}{27}e^{11/4}\,2^{j-1}(j!)^2
<2560\,2^{j-1}(j!)^2.
$$

This uses $((j-1)/e)^{j-1}\leq(j-1)!$ and $e^{11/4}<16$.

## Gaussian Gram operator

The full coherent kernel is the formal identity

$$
K_c(x,y)=\det(I-Z(x)Z(y)^*)^{-c/2}.
$$

On the degree-$k$ matrix Fock space $\operatorname{Sym}^k\mathcal W$, denote its Gram operator by $D_k(c)$. The cycle-index exponential formula gives the exact all-degree expression

$$
D_k(c)=\sum_{\sigma\in\mathfrak S_k}
\left(\frac c2\right)^{\#\operatorname{cycles}(\sigma)}P_\sigma,
\qquad \|P_\sigma\|\leq1,
\qquad P_{\mathrm{id}}=I.
\tag{2}
$$

Here $P_\sigma$ is the compression of an index-permutation unitary. To see the norm assertion directly, write a Hilbert–Schmidt matrix as a vector with two tensor indices. The kernel

$$
\prod_{C\text{ cycle of }\sigma}\operatorname{Tr}(ZW^*)^{|C|}
$$

permutes the first matrix indices among the $k$ tensor factors and leaves the second indices in place. That permutation is unitary before compression to symmetric matrices and symmetric tensor powers. Equation (2) follows by exponentiating $\frac c2\sum_{l\geq1}\operatorname{Tr}(ZW^*)^l/l$; the coherent $1/k!$ normalization converts its degree-$k$ coefficient precisely into the displayed operator. No conjectured Gaussian Schur eigenvalue formula or extrapolation from low degree is used.

For $c=-t$, $t>0$, normalize

$$
\widehat D_k(-t)=\frac{D_k(-t)}{(t/2)^k}.
$$

The nonidentity permutations in (2) give

$$
\begin{aligned}
\|\widehat D_k(-t)-(-1)^kI\|
&\leq\frac{(t/2)_k}{(t/2)^k}-1\\
&=\prod_{j=0}^{k-1}\left(1+\frac{2j}{t}\right)-1\\
&\leq\exp\left(\frac{k(k-1)}t\right)-1.
\end{aligned}
\tag{3}
$$

The rising-factorial identity in the first line is the elementary cycle enumerator for permutations. This is a dimension-independent operator estimate.

## Triangular jet estimate

Let $T_{kr}:\operatorname{Sym}^r\mathcal H\to\operatorname{Sym}^k\mathcal W$ be the degree-$r$ coefficient of $Z(x)^{\otimes k}/\sqrt{k!}$, measured against the source component $x^{\otimes r}/\sqrt{r!}$. It vanishes for $k>r$. The diagonal is $T_{rr}=L_1^{\otimes r}$ on the symmetric power, so $2^{-r/2}T_{rr}$ is an isometry.

Put $d=r-k\geq1$. Decompose the target Fock space according to the number $\ell$ of particles in $\mathcal W_0^\perp$. These sectors are orthogonal. In a fixed sector, $\ell$ nonlinear factors have positive excess degrees $m_1+\cdots+m_\ell=d$, while the other $k-\ell$ factors are tangent. The coherent factorial normalization gives

$$
\left\|2^{-k/2}T_{kr}\right\|^2
\leq\frac{r!}{k!}
\sum_{\ell=1}^{\min(k,d)}\binom{k}{\ell}
\left([z^d]\left(\sum_{m\geq1}g_mz^m\right)^\ell\right)^2.
\tag{4}
$$

In detail, the sector projection contributes $\sqrt{\binom{k}{\ell}}$, rather than $\binom{k}{\ell}$, because the tangent and normal spaces are orthogonal. The remaining factor is $\sqrt{r!/k!}$. Squaring and summing orthogonal sectors gives (4). Within a sector, the usual Hilbert tensor regrouping and symmetrization maps are contractions; only the displayed factorials remain.

By (1), the coefficient in (4) is bounded by

$$
128^{d/2}\binom{d-1}{\ell-1}\sqrt{(d-\ell+1)!}.
$$

There are $\binom{d-1}{\ell-1}$ positive compositions of $d$, and $\prod_i m_i!\leq(d-\ell+1)!$. For $1\leq k<r\leq P$, use

$$
\frac{r!}{k!}\leq P^d,\quad
\binom{k}{\ell}\leq\frac{P^\ell}{\ell!},\quad
(d-\ell+1)!\leq P^{d-\ell},\quad
\binom{d-1}{\ell-1}^2\leq4^{d-1}.
$$

Since $\sum_{\ell\geq1}1/\ell!<2$, (4) yields

$$
\boxed{\quad
\left\|2^{-k/2}T_{kr}\right\|^2
\leq(512P^2)^{r-k}.
\quad}
\tag{5}
$$

This estimate is uniform over the entire conformal-weight spectrum. Every series used in its proof is truncated at degree $P$; no convergence of an infinite majorant is assumed.

## Uniform Gram comparison

Rescale the source length-$r$ subspace by $t^{-r/2}$. On degrees at most $P$, the resulting jet map has blocks

$$
\mathcal A_{kr}(t)=2^{-k/2}t^{(k-r)/2}T_{kr}.
$$

Write $\mathcal A=\mathcal I+\mathcal E$, where $\mathcal I$ is the block-diagonal isometric tangent embedding. If $t\geq8192P^2$, (5) gives

$$
\|\mathcal E_{kr}\|\leq\left(\frac14\right)^{r-k}
\qquad(k<r).
$$

Both row and column sums of this numerical block majorant are at most $\sum_{d\geq1}4^{-d}=1/3$. The Hilbert-space Schur test therefore gives

$$
\|\mathcal E\|\leq\frac13.
\tag{6}
$$

Let $J$ act by $(-1)^k$ on matrix Fock degree $k$. Equations (3) and $t\geq8192P^2$ imply

$$
\widehat D(-t)=J+\Delta,
\qquad
\|\Delta\|\leq e^{1/8192}-1\leq\frac1{8191}.
\tag{7}
$$

The last inequality follows from $e^x\leq(1-x)^{-1}$ for $0\leq x<1$. Pulling this Gram operator back by $\mathcal A$ gives the normalized Virasoro form. Its distance from the alternating source involution $J_{\mathcal H}=\mathcal I^*J\mathcal I$ is at most

$$
\begin{aligned}
\|\mathcal A^*\widehat D\mathcal A-J_{\mathcal H}\|
&\leq2\|\mathcal E\|+\|\mathcal E\|^2
+\|\Delta\|(1+\|\mathcal E\|)^2\\
&\leq\frac79+\frac{16}{9\cdot8191}<1.
\end{aligned}
\tag{8}
$$

The vacuum is a separate positive block and does not affect this estimate.

For a sharper degree-specific threshold, take the square root of the right side of (4) as a numerical $(k,r)$ entry, multiply it by $t^{-(r-k)/2}$, and use the square root of the resulting maximum row sum times maximum column sum as an upper bound $\varepsilon_P(t)$ for $\|\mathcal E\|$. In fact $\mathcal I^*J\mathcal E=0$: the tangent embedding contains no normal particles, whereas every off-diagonal jet has at least one. Thus the sufficient scalar condition can be sharpened to

$$
\varepsilon_P(t)^2+
\left(e^{P(P-1)/t}-1\right)(1+\varepsilon_P(t))^2<1.
$$

All coefficients in this finite computation are supplied by the explicit $M_j$ bounds. The left side decreases to zero with $t$, so it gives a constructive threshold by increasing $t$ until the inequality holds. The closed bound $8192P^2$ above avoids any such degree-by-degree computation.

## Filtration and quotient

All maps preserve conformal weight, and each fixed-weight space is finite-dimensional. The restriction of (8) to any prefix of lengths $0,\ldots,r$, $r\leq P$, remains within distance strictly less than one of its alternating involution. The straight-line path between those Hermitian forms is invertible throughout: multiplication by the involution reduces invertibility to the Neumann-series criterion. Therefore its inertia equals the oscillator inertia, and every prefix is nondegenerate.

The difference of consecutive inertias is entirely positive for even new length and entirely negative for odd new length. Orthogonal complementation inside a nondegenerate prefix consequently gives the asserted definite sign $(-1)^r$ on each layer.

The kernel of the map from the universal vacuum module to the simple vacuum VOA is the full contravariant radical. Its intersection with a nondegenerate restricted space is zero. Hence the theorem passes unchanged to the simple quotient. The established filtered equivalence between the problem's two-point form and the contravariant form then proves the stated version for that two-point form as well.

## Scope and linear threshold

This gives a constructive central-charge region for **every** finite degree without a conformal-weight cutoff. The sufficient threshold is quadratic, $8192P^2$. It is not a claim that positivity requires a quadratic threshold.

The universal vacuum determinant at weight $2P$ has its first minimal-model zero at

$$
c_{2,2P+1}=10-6P-\frac{12}{2P+1},
$$

so a sharp universal nondegeneracy boundary naturally lies at a charge of magnitude linear in $P$. The present absolute-norm perturbation method loses that scale. Already the intrinsic first correction on the lowest degree-$P$ symbol has size $(22/5)\binom P2$. A termwise absolute estimate around the oscillator limit therefore pays a quadratic cost before higher coefficients can cancel or resum. The [linear-gap note](linear-gap/README.md) records this obstruction and an exact resummation model.

The estimate supplies no conclusion at arbitrarily high degree for a fixed $q$. In the minimal models one must eventually quotient genuine singular vectors; beyond the region covered here, those quotient relations and their sign effects remain essential. Reaching the full research proposition still requires a mechanism at the critical charges and all lengths, rather than a further increase of the negative-charge constant in this theorem.
