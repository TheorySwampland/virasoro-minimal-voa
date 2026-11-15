# Cubic scalar reduction

Status: an exact coefficient formula and an exact reduction from a two-variable rational sum to a one-variable harmonic sum. A closed formula for the projected norm, a positive Casimir integral, and a proof of monotonicity were not obtained by this route. The scalar bounds were subsequently closed by the parent task using analytic tails and exact prefixes; this note preserves the independent structural reduction.

## Labelled coefficient

Let $a,b,c\ge2$, $h=a+b+c$, and let $E_{abc}$ denote the labelled third derivative coefficient of $E=(1+U)^{-2}$. Repeated labels are allowed: $E_{abc}$ equals the ordinary monomial coefficient multiplied by the factorial of each multiplicity. Define

$$
\mathcal B(a,b,c)=1+
\frac{ab}{(a+b)(a+b+1)}+
\frac{ac}{(a+c)(a+c+1)}+
\frac{bc}{(b+c)(b+c+1)}
+\frac{abc}{h(h+1)}
\left(\frac1{a+b+1}+\frac1{a+c+1}+\frac1{b+c+1}\right).
$$

Then the Volterra recurrence simplifies exactly to

$$
E_{abc}=(a-1)(b-1)(c-1)\mathcal B(a,b,c).
$$

To derive it, write $k_a=a(a^2-1)/2$. The first two labelled Hill coefficients are

$$
U_a=-\frac{a-1}{2},\qquad
U_{ab}=\frac{(a-1)(b-1)[a(a+1)+b(b+1)]}
{4(a+b)(a+b+1)},
$$

and $U_{abc}=-(k_aU_{bc}+k_bU_{ac}+k_cU_{ab})/[h(h+1)]$. The reciprocal-square expansion gives

$$
E_{abc}=-2U_{abc}
+6(U_{ab}U_c+U_{ac}U_b+U_{bc}U_a)
-24U_aU_bU_c.
$$

Substitution and the identity

$$
a(a+1)+(h-a)(h-a+1)=h(h+1)-2a(h-a)
$$

give the displayed positive formula.

Every summand in $\mathcal B-1$ is positive. Moreover,

$$
1<\mathcal B<1+\frac34+\frac16=\frac{23}{12}.
$$

Here each pair fraction is less than $1/4$, while the last term is at most

$$
\frac{ab+ac+bc}{2h(h+1)}\le\frac{h}{6(h+1)}<\frac16.
$$

## Full scalar norm

Let $a_h$ be the full, unprojected functional norm in the parent scalar recurrence. With $A_n=(n^3-n)/12$, the conversion from partitions to ordered labelled triples gives

$$
a_h=\frac1{6(h-1)^2}
\sum_{\substack{a,b,c\ge2\\a+b+c=h}}
\frac{E_{abc}^2}{A_aA_bA_c}
=\frac{288}{(h-1)^2}
\sum_{\substack{a,b,c\ge2\\a+b+c=h}}
\frac{a-1}{a(a+1)}\frac{b-1}{b(b+1)}\frac{c-1}{c(c+1)}
\mathcal B(a,b,c)^2.
$$

This is a positive rational sum. The elementary one-variable factor has generating function

$$
\sum_{n\ge2}\frac{n-1}{n(n+1)}z^n
=\left(1-\frac2z\right)\log(1-z)-2.
$$

The uniform bound on $\mathcal B$ therefore gives simple positive bounds for the full norm. Those bounds do not directly bound the normalized quasiprimary projection: its alternating coefficient extraction can have large cancellations, and an entrywise majorant does not commute with the quasiprimary projector. No such implication is asserted here.

## Inner sum

Fix $a$ and put $s=h-a$, $c=s-b$. Denote the rational summand, including its factor $288/(h-1)^2$, by $\mathcal S(a,b;h)$. Its symmetry under $b\leftrightarrow c$ gives the exact partial fraction form

$$
\begin{aligned}
\mathcal S={}&P_0+P_2bc
+A_0\left(\frac1b+\frac1c\right)
+A_1\left(\frac1{b+1}+\frac1{c+1}\right)\\
&+B_0\left(\frac1{a+b}+\frac1{a+c}\right)
+B_1\left(\frac1{a+b+1}+\frac1{a+c+1}\right)\\
&+D_0\left(\frac1{(a+b)^2}+\frac1{(a+c)^2}\right)
+D_1\left(\frac1{(a+b+1)^2}+\frac1{(a+c+1)^2}\right),
\end{aligned}
$$

where all eight coefficient functions depend only on $a,h$. They are saved in `coefficient.wl`. Two particularly simple ones are

$$
D_0=-\frac{288a^2}{(h-1)h(h+1)},\qquad
D_1=-\frac{288(a-1)(a+2)}{h(h+1)(h+2)}.
$$

The pole locations and degree bound prove that this list is complete. In the variable $b$, there are simple poles at $0,-1,s,s+1$, double poles at $-a,-a-1,h,h+1$, and a polynomial part of degree at most two. Symmetry reduces the polynomial part to $P_0+P_2bc$. `residue.wl` obtains the pole coefficients from residues and first derivatives, subtracts them, and verifies the remaining polynomial identity algebraically.

Writing $H_n^{(k)}=\sum_{j=1}^n j^{-k}$ and $H_n=H_n^{(1)}$, the exact inner sum is

$$
\begin{aligned}
\sum_{b=2}^{s-2}\mathcal S={}&
(s-3)P_0+\frac{(s-1)(s+4)(s-3)}6P_2\\
&+2A_0(H_{s-2}-1)+2A_1(H_{s-1}-3/2)\\
&+2B_0(H_{h-2}-H_{a+1})
+2B_1(H_{h-1}-H_{a+2})\\
&+2D_0(H_{h-2}^{(2)}-H_{a+1}^{(2)})
+2D_1(H_{h-1}^{(2)}-H_{a+2}^{(2)}).
\end{aligned}
$$

The full norm is the sum of this expression over $2\le a\le h-4$. The saved expression is `inner-harmonic.wl`. The coefficient functions have mixed signs; the harmonic reduction is an exact identity, not a termwise positivity or monotonicity proof.

## Computation record

Run the structural calculation with:

```sh
WolframKernel -script research/virasoro-graded-unitarity/work/volterra-bound/scalar/recurrence/cubic/residue.wl
```

The initial generic `Apart` followed by `Sum` attempt in `sum.wl` produced a much larger decomposition, and its inner symbolic sum exceeded the explicit 120-second limit. The residue reduction avoids that generic summation and finishes in seconds. The polynomial residual factors exactly to zero. Both symbolic processes terminated; no ongoing computation is required by this record.

An exploratory fit using ordinary and second-order harmonic numbers at full and half weight, with simple or double candidate Casimir poles $2,6,12,20$, did not produce a low-degree formula. That failed ansatz supplies no evidence against a different closed form and is not used in any conclusion.
