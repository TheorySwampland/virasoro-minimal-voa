# Scalar norm certificate

This computation concerns the rank-one two-fermion maps from fixed Virasoro length three and four. It replaces full quasiprimary Gram inversion by exact scalar coefficient extraction. The exact prefix certificate, combined with the [analytic kernel tail](../kernel/README.md), proves $R_3(h)\le2$ for every even $h\ge12$ and $R_4(h)\le41/4$ for every even $h\ge20$. The calculation and its mathematical reduction remain subject to independent review.

## Current coefficient

Use the [Schwarzian Volterra coordinate](../../fermion-anchor/volterra.md)

$$
u''+Q(w)u=0,\qquad u(0)=0,\quad u'(0)=1,
\qquad Q(w)=\frac12\sum_{n\ge2}(n^3-n)y_nw^{n-2}.
$$

Write $u(w)/w=1+U(y,w)$ and

$$
u(w)^{-2}=w^{-2}(1+U)^{-2}.
$$

For a multiset $\lambda$ of mode indices, let $U_\lambda$ denote its ordinary monomial coefficient in $u/w$, with its factor $w^{|\lambda|}$ suppressed. Then

$$
U_\varnothing=1,\qquad
U_\lambda=-\frac{1}{h(h+1)}
\sum_{n\in\operatorname{supp}\lambda}\frac{n^3-n}{2}U_{\lambda\setminus n},
\qquad h=|\lambda|.
$$

The sum is over distinct values, because these are ordinary multivariate monomial coefficients. Inverting the series and squaring gives the coefficient $E_\lambda$ of $(1+U)^{-2}$. This is the direct implementation in [sequence.py](sequence.py).

The extreme two-fermion coefficient of the corresponding coherent derivative is, up to an irrelevant overall sign,

$$
\ell(U_\lambda^{\mathrm{state}})
=\frac{E_\lambda\prod_n m_n!}{h-1}.
$$

The factor $h-1$ converts the current kernel coefficient to the state coefficient of $a_{-1}b_{-(h-1)}$. The oscillator norm of that basis derivative is $\prod_n m_n!A_n^{m_n}$, where $A_n=(n^3-n)/12$. Hence the squared norm of the unprojected functional on the degree-$p$ oscillator space is exactly

$$
a_{p,h}=\sum_{\substack{|\lambda|=h\\\ell(\lambda)=p}}
\frac{E_\lambda^2\prod_n m_n!}{(h-1)^2\prod_n A_n^{m_n}}.
$$

## Global projection

Let $v_{p,h}$ be the oscillator representer of this extreme functional. The two-current map is globally conformally equivariant. Since the norm of $a_{-1}b_{-(h-1)}$ has magnitude $h-1$, its lowering action gives

$$
L_1v_{p,h}=(h-2)v_{p,h-1},
\qquad
L_1^jv_{p,h}=\frac{(h-2)!}{(h-j-2)!}v_{p,h-j}.
$$

Apply the self-adjoint quasiprimary projector

$$
P_h=\sum_{j\ge0}
\frac{(-1)^j\Gamma(2h-j-1)}{j!\Gamma(2h-1)}L_{-1}^jL_1^j.
$$

The [two-fermion current normalization](../../quartic/README.md) then gives the exact scalar row norm

$$
\boxed{\quad
R_p(h)=\binom{2h-2}{h-2}
\sum_{j=0}^{h-2p}
\frac{(-1)^j\Gamma(2h-j-1)}{j!\Gamma(2h-1)}
\left(\frac{(h-2)!}{(h-j-2)!}\right)^2 a_{p,h-j}.
\quad}
$$

This is the full quasiprimary source norm, before restricting to the Yang–Lee cluster subspace. The formula involves only scalar rational arithmetic. Its alternating cancellation is performed exactly; no floating-point tolerance or asymptotic inference enters the finite bounds.

At odd weight the map vanishes identically: the Virasoro states are internal symplectic singlets, whose two-current coefficient is symmetric under exchange of the two mode indices, whereas an odd-weight bilinear quasiprimary is antisymmetric. Thus the even-weight ranges contain every nonzero quasiprimary contribution.

For example, it reproduces the independently obtained full quartic source norms

$$
R_4(20)=\frac{174240121771981}{17331260596650},
\qquad
R_4(24)=\frac{127266913653035591}{24922204607550250}.
$$

The [Jacobi reformulation](recurrence/README.md) explains this transform as global-block coefficient extraction and records an analytic recurrence route. No conjectured monotonicity is needed by the finite-prefix-plus-tail proof.

## Streaming quartic formula

The direct multivariate recursion retains more intermediate data than needed for a long certified prefix. The streaming implementation [prefix.py](prefix.py) uses labelled derivatives. For mode labels $a,b,c,d\ge2$, define

$$
d_2(a,b)=\frac{a(a+1)+b(b+1)}{(a+b)(a+b+1)},
$$

$$
d_3(a,b,c)=\frac{a(a+1)d_2(b,c)+b(b+1)d_2(a,c)+c(c+1)d_2(a,b)}{(a+b+c)(a+b+c+1)},
$$

and, with $h=a+b+c+d$,

$$
d_4(a,b,c,d)=\frac{\sum_i n_i(n_i+1)d_3(n_1,\ldots,\widehat n_i,\ldots,n_4)}{h(h+1)}.
$$

The labelled $p$th derivative of $u/w$ is $(-1)^p2^{-p}\prod_i(n_i-1)d_p$. Set

$$
J_4=60-12\sum_{i<j}d_2(n_i,n_j)
+3\sum_{i<j<k}d_3(n_i,n_j,n_k)
+3\sum_{\text{three pairings}}d_2(n_i,n_j)d_2(n_k,n_l)-d_4.
$$

The set-partition chain rule for $(1+U)^{-2}$ gives its fourth labelled derivative as $\prod_i(n_i-1)J_4/8$. Therefore

$$
a_{4,h}=\frac{324}{(h-1)^2}
\sum_{\substack{a\ge b\ge c\ge d\ge2\\a+b+c+d=h}}
\frac{J_4(a,b,c,d)^2}{\prod_n m_n!}
\prod_{n\in\{a,b,c,d\}}\frac{n-1}{n(n+1)}.
$$

Only pair and triple values are cached. Quartic tuples are streamed and discarded. Independent weights can be computed in separate processes; the parent applies the scalar projector and writes every completed weight immediately. This avoids the memory growth of retaining quartic coefficient and split tables.

## Certificate boundary

[certificate.py](certificate.py) checks every required even weight in the finite prefix against the rational targets

$$
R_3(h)\le2\quad(h\ge12),
\qquad R_4(h)\le\frac{41}{4}\quad(h\ge20).
$$

The [saved certificate](certificate.json) passed. It checks 23 cubic weights from $12$ through $56$ and 96 quartic weights from $20$ through $210$. Their respective maxima are

$$
R_3(12)=\frac{1239262}{875875}<2,
\qquad
R_4(20)=\frac{174240121771981}{17331260596650}<\frac{41}{4}.
$$

The [analytic kernel estimate](../kernel/README.md) has the form

$$
R_p(h)\le C_p\frac{\exp\!\left(1+\frac{p(4p-1)}{h^2-4p^2-1}\right)
(1+2\log h)^{p-1}}{(h-1)h(2h-1)},
\qquad C_3=3174,\quad C_4=\frac{1374987}{32}.
$$

It proves the cubic target for every $h\ge58$ and the quartic target for every $h\ge212$. There is therefore no uncovered even weight. The certificate's tail-start parameters agree with these analytic thresholds. The script verifies only the finite inequalities, coverage, data hashes, and normalization agreement between the direct and streaming implementations on their common range; it does not automatically verify the analytic tail theorem or the Virasoro-to-Volterra derivation.

The streaming computation had already reached weight $384$ when the sharper tail threshold was communicated, so the active batch completed naturally through $386$. Those extra saved values are not needed for the theorem. The resumed run from $121$ through $386$ took about 93 seconds with four workers, with maximum reported worker resident memory about 372 MB. The script's live handle returned successful completion; no computation remains running.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 python research/virasoro-graded-unitarity/work/volterra-bound/scalar/sequence.py --degree 3 --max-weight 100 --output research/virasoro-graded-unitarity/work/volterra-bound/scalar/cubic.jsonl
uv run --with python-flint==0.9.0 python research/virasoro-graded-unitarity/work/volterra-bound/scalar/sequence.py --max-weight 60
uv run --with python-flint==0.9.0 python research/virasoro-graded-unitarity/work/volterra-bound/scalar/prefix.py --max-weight 210 --workers 4
uv run --with python-flint==0.9.0 python research/virasoro-graded-unitarity/work/volterra-bound/scalar/certificate.py --cubic-tail-start 58 --quartic-tail-start 212
```

For an interrupted streaming run, add `--resume` with the same output path. The script requires the saved weights to form a contiguous completed prefix and continues after its last weight. A live process must be polled or allowed to finish before using this option.
