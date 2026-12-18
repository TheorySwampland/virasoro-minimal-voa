# AFLT factor obstruction

> Local paper files are available in this directory at commit `ba4c7c21285a`.

The AFLT orthogonal basis does not directly provide a basis compatible with the Virasoro PBW-length filtration. The obstruction is visible at weight two: its commuting integrals mix the Virasoro vacuum factor with the auxiliary Heisenberg factor, and its natural sign operator does not restrict to the required sign on the stress tensor. This rules out the direct import of AFLT signs, not every possible transformation of the basis.

## Source

Alba–Fateev–Litvinov–Tarnopolsky, [arXiv:1012.1312v4](https://arxiv.org/abs/1012.1312v4), constructs the orthogonal basis for `Vir⊗H`, with `[a_n,a_m]=(n/2)δ_{n+m,0}` and commuting Virasoro and Heisenberg actions. Section 2 gives the weight-two vectors. Appendix C gives the commuting integral `I_3` diagonalized by them. Its original pairing is bilinear, with coefficients left unconjugated in Eq. (2.13); at the real specialization used below the displayed vector coefficients are real, so it agrees with the Hermitian form on these vectors.

Fukuda–Nakamura–Matsuo–Zhu, [arXiv:1509.01000v2](https://arxiv.org/abs/1509.01000v2), §3.3 and §8, gives the SHc realization and the Burge restriction. The auxiliary Heisenberg factor remains present; §7.3 explicitly identifies its character factor. Restricting labels to remove null vectors does not remove that tensor factor.

Author sources were downloaded on 2026-11-15 and saved as [AGT-CFT.tex](https://arxiv.org/src/1012.1312v4) and [FNMZv2.tex](https://arxiv.org/src/1509.01000v2), with their bibliography files. Their arXiv version dates are 2011-05-10 and 2015-09-11 respectively.

The respective SHA-256 hashes are `de3c1e9f038750f20588ae2b41d9be6ce2ba1067aedbeb02e154add72935ac6b` and `fe303a7ffaff697860411d1c65a78f0f0b40f817d7d6292312e7ea57e601eb4f`.

## Integral does not preserve the Virasoro factor

Work in `V_q⊗F`, where `F` is the auxiliary positive Heisenberg Fock space. Write `|0⟩` for its vacuum, and abbreviate `Ω⊗|0⟩` by `Ω`. The source gives

\[
I_3=\sum_{k\ne0}a_{-k}L_k
+2iQ\sum_{k>0}k a_{-k}a_k
+\frac13\sum_{i+j+k=0}a_i a_j a_k,
\qquad c=1+6Q^2.
\]

Our calculation on `T=L_{-2}Ω` is immediate from the vacuum relations:

\[
I_3T=\frac{c_q}{2}a_{-2}\Omega\ne0.
\]

Only `k=2` contributes to the first sum; the other two terms annihilate the Heisenberg vacuum. Thus the pure Virasoro subspace `V_q⊗|0⟩` is not invariant under `I_3`. At weight two its dimension is one, so no `I_3` eigenvector can lie in its nonzero stress line. This holds for every odd `q≥5`; the minimal-model quotient has no additional relation at weight two that could kill either side.

## Exact sign calculation

Choose

\[
b=i\sqrt{2/q},\quad x=b^2=-2/q,\quad
Q=b+b^{-1},\quad P=Q/2.
\]

Then `Δ=Q²/4−P²=0`, and `c=13+6x+6/x=c_q`. Quotienting by `L_{-1}Ω=0` leaves three weight-two AFLT vectors, read from the source formulas:

\[
\begin{aligned}
v_2&=-2Qb^{-1}T-2Q(2Q+b^{-1})a_{-1}^2\Omega
-2ib^{-1}Q(2Q+b^{-1})a_{-2}\Omega,\\
v_{11}&=-2bQT-2Q(2Q+b)a_{-1}^2\Omega
-2ibQ(2Q+b)a_{-2}\Omega,\\
v_m&=-T+a_{-1}^2\Omega-iQa_{-2}\Omega.
\end{aligned}
\]

All coefficients are real. In the basis `(T,a_{-1}²Ω,a_{-2}Ω)`, the tensor Shapovalov Gram matrix is `diag(c_q/2,1/2,1)`. Direct substitution gives mutually orthogonal vectors with norms

\[
\begin{aligned}
S(v_2,v_2)&=\frac{4(x-1)(x+1)^2(x+2)(2x+3)}{x^3}>0,\\
S(v_{11},v_{11})&=-\frac{4(x-1)(x+1)^2(2x+1)(3x+2)}{x^2}>0,\\
S(v_m,v_m)&=\frac{(x+2)(2x+1)}x=\frac{c_q+2}{3}<0.
\end{aligned}
\]

The signs hold throughout `−2/5≤x<0`. Thus the natural AFLT fundamental symmetry `J_A`, positive on `v_2,v_{11}` and negative on `v_m`, satisfies

\[
J_AT=T+\frac{3c_q}{c_q+2}v_m
=\frac{2(1-c_q)}{c_q+2}T
+\frac{3c_q}{c_q+2}(a_{-1}^2-iQa_{-2})\Omega.
\]

The nonzero Heisenberg component proves `J_AT≠−T`, whereas the desired filtration operator necessarily has `σT=−T`. In particular the ambient positive form produced by taking absolute AFLT norms does not come with the required sign operator on the Virasoro factor.

## Projection loses orthogonality

Let `π` discard every term with an auxiliary oscillator. Then

\[
\pi v_2=-2Qb^{-1}T,\qquad
\pi v_{11}=-2bQT,\qquad
\pi v_m=-T.
\]

All three are nonzero and lie on the same nonisotropic line, so they cannot remain mutually orthogonal. For instance `S(πv_2,πv_m)=c_qQ/b≠0`. This gives a concrete obstruction to obtaining a Virasoro orthogonal basis by simply stripping the Heisenberg modes from AFLT vectors.

A useful future construction would need to combine AFLT vectors while controlling both their indefinite norms and their Virasoro PBW filtration. Orthogonality, Burge admissibility, and a factorized norm formula by themselves do not establish those controls.

The exact weight-two Gram matrix, orthogonality, sign-operator formula, and projected pairing are reproduced by `uv run research/virasoro-graded-unitarity/work/cherednik/aflt/check.py`; see [check.py](check.py) and [its output](check-output.txt).
