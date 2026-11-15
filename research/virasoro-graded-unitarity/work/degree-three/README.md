# Degree-three exploration

This batch gives a [complete analytic proof through filtration degree three](theorem.md), for every odd $q\geq5$ and every weight. It does not extend the previous finite determinant cutoff. The central development is the comparison with ordinary unitarity at $c=1$ described below; the exact calculations here helped identify the operator structure. The result remains subject to independent review.

## Matrix reduction

At weight $h\geq6$, choose a $c$-independent quasiprimary basis compatible with Virasoro length. At even weight, the lower length-two quasiprimary is a line with form

$$
S_2(c)=a c(c+r),\qquad a>0,\qquad r=r_h>0.
$$

The raw cross block with cubic quasiprimaries has the form $c^2b+cd$. Subtracting $b/a$ times the lower vector from the cubic lifts is a $c$-independent basis change and makes the cross block $cM$, with $M=d-rb$. Write the resulting raw cubic block as

$$
H(c)=c^3A+c^2B+cC,
$$

where $A$ is the positive oscillator form. The cubic Schur complement divided by $c$ is

$$
F(c)=c^2A+cB+C-\frac{MM^t}{a(c+r)}.
$$

At odd weight there is no lower length-two quasiprimary, so the last term is absent. For $c=-t<0$ with $t>r$, the desired negative definiteness of the cubic layer is equivalent to positive definiteness of

$$
F(-t)=t^2A-tB+C+\frac{MM^t}{a(t-r)}.
$$

The pair-operator mechanism identifies $A^{-1}B$ with the sum of the three length-two correction operators $r(\mathcal C_{ij})$ on $\operatorname{Sym}^3D_2$. The [pair-channel note](racah/README.md) proves the relevant all-weight bounds. The [coherent-kernel lemma](../triple-form/cumulant.md) proves this identification algebraically in every weight.

## Ordinary unitarity comparison

The vacuum Virasoro representation at $c=1$ embeds in a positive free-boson Fock representation. Therefore its Gram form is positive semidefinite on every subspace, including the $c$-independent modified cubic lifts above. In particular,

$$
H(1)=A+B+C\succeq0,
\qquad C\succeq-A-B.
$$

No estimate of the connected six-point coefficient $C$ is necessary. The rank-one correction in $F(-t)$ is positive semidefinite, so

$$
\boxed{\quad F(-t)\succeq(t+1)\bigl[(t-1)A-B\bigr].\quad}
$$

This estimate holds as a quadratic-form inequality and can be restricted to any chosen subspace. It does not require that the subspace be invariant under $B$.

The [pair-channel bound](racah/README.md) gives

$$
B\preceq\frac{521}{70}A\qquad(h\geq8).
$$

For every odd $q\geq7$, $t=-c_q\geq68/7$ and

$$
t-1-\frac{521}{70}\geq\frac{89}{70}>0.
$$

Thus the comparison proves strict cubic positivity at every $h\geq8$ for these charges.

At $q=5$, let $e$ be the nonzero quasiprimary leading symbol obtained from the weight-four singular vector multiplied by a derivative of $T$. It is the symmetric lowest-pair channel. The actual singular ideal supplies a lift of $e$ in the radical, so $F(-22/5)e=0$. On the oscillator-orthogonal complement of this line, the sharper pair-channel bound is

$$
B\preceq\frac{87}{70}A.
$$

Consequently the comparison is strictly positive on that complement:

$$
F(-22/5)|_{e^\perp}\succeq
\frac{27}{5}\left(\frac{17}{5}-\frac{87}{70}\right)A
=\frac{4077}{350}A>0.
$$

The known radical line is therefore the entire kernel. This yields the required positive quotient at $q=5$. The [complete theorem](theorem.md) assembles the pair-operator and radical-line identifications and handles the exceptional weight-six scalar block directly; weight seven has no new cubic quasiprimary, and smaller weights are covered by the length-two theorem.

## Coefficient experiment

`coefficient.py` constructs a nested $c$-independent quasiprimary basis from the kernel of $L_1$. It uses the previous exact commutator engine without modifying that engine or its saved results. At even weight it computes the polynomial matrix

$$
N(c)=\frac{vv^t-S_2(c)H_{\mathrm{raw}}(c)}{c^2};
$$

at odd weight it uses $N(c)=H(c)/c$. At negative charge below the lower length-two root, positive definiteness of $N$ is equivalent to the desired cubic sign.

The exact new experiment at weights $6\leq h\leq20$ found that, after $c=-22/5-x$, every coefficient matrix is positive semidefinite for every $h\geq8$. The constant coefficient has a one-dimensional kernel; every higher coefficient is positive definite. Weight six is exceptional, but shifting there by $c=-68/7-x$ makes every coefficient positive semidefinite. These are finite observations about matrix coefficients, not a proof that the coefficient pattern holds at every weight. The ordinary-unitarity comparison above makes that stronger coefficient-by-coefficient assertion unnecessary for the intended sign theorem.

## Failed Laplacian model

The $q=5$ constant coefficient has radical top symbol equal to the power sum $p_{h-6}$ in the quotient $\mathbb C[x_1,x_2,x_3]^{S_3}/(x_1+x_2+x_3)$. Put $t=-e_2$ and $u=e_3$. Newton's recurrence $p_n=t p_{n-2}+u p_{n-3}$ makes the radical coordinates positive in the monomial basis $t^a u^b$, $2a+3b=h-6$. This suggested a graph-Laplacian proof by nonpositive off-diagonal entries.

`laplacian.py` puts the exact constant matrix in precisely this state-symbol basis. The suggestion fails at weight eighteen. In the basis $(t^6,t^3u^2,u^4)$ the radical is $(2/3,8,1)$, but the off-diagonal signs are $(-,-,+)$. In the normalization of the generated matrix, the positive entry is

$$
N_{12}(-22/5)=\frac{1299074774251410210816000}{323}>0.
$$

The product of the three off-diagonal signs is positive, so diagonal sign flips cannot make all three entries nonpositive. This excludes the proposed simple monomial-Laplacian argument, without affecting positivity or excluding a different basis with additional structure.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/degree-three/coefficient.py --max-weight 20 --output research/virasoro-graded-unitarity/work/degree-three/coefficient.jsonl
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/degree-three/laplacian.py
```

The exact matrix data are retained in `coefficient.jsonl` and `laplacian.json`. The code uses rational arithmetic throughout. These experiments suggest and distinguish mechanisms; the comparison inequality and pair-channel bound are algebraic all-weight arguments, independent of their finite output.
