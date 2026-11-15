# General pair bound

The exact three-particle projector calculation extends to every particle number by a triangle estimate. This proves an all-weight bound for the first subleading Gram coefficient whenever it is identified with the pair operator. It does not control the remaining higher-degree coefficients or establish graded positivity by itself.

For $p\ge3$, let $P_{ij}$ project factors $i,j$ of $D_2^{\otimes p}$ onto their lowest $D_4$ channel, and put

$$
Q_{ij}=I-P_{ij},\qquad
\mathcal H_p=\sum_{i<j}Q_{ij}.
$$

On $\operatorname{Sym}^3D_2$, the preceding [recoupling calculation](../../degree-three/racah/README.md) gives

$$
\mathcal H_3^2\ge\frac{13}{9}\mathcal H_3.
$$

Indeed, the nonzero lowest-pair eigenvalue in total quasiprimary degree $N$ is $1+2(-1)^N(4)_N/(8)_N$, at most $14/9$ for $N\ge2$; degree zero is the joint projector kernel and degree one is absent.

For a triple $T$ of particle indices, write $\mathcal H_T=\sum_{\{i,j\}\subset T}Q_{ij}$. On a globally symmetric vector, its three selected factors are symmetric, so the same local inequality holds with spectator factors. Pair projectors on disjoint index sets commute, and the product of their complements is positive semidefinite. Counting adjacent and disjoint edge pairs therefore gives

$$
\mathcal H_p^2\ge
\sum_{|T|=3}\mathcal H_T^2-(p-3)\mathcal H_p
\ge\left(\frac{13}{9}(p-2)-(p-3)\right)\mathcal H_p
=\frac{4p+1}{9}\mathcal H_p.
$$

The subtraction coefficient counts each diagonal $Q_{ij}^2=Q_{ij}$ in $p-2$ triangles. Each ordered pair of distinct overlapping edges occurs in one triangle, while the omitted disjoint products are nonnegative. This is the projection-algebra triangle method used in [Caputo, arXiv:0807.3415, §1.1](https://arxiv.org/html/0807.3415#S1.SS1); the local representation and constant here are the $D_2$ calculation above.

The kernel of $\mathcal H_p$ is exactly the lowest $D_{2p}$ tower. To see this, a kernel vector lies in every pair ground channel, so $C_{ij}=12$ on that vector. The Casimir addition identity

$$
\sum_{i<j}C_{ij}=C_{\rm total}+(p-2)\sum_i C_i,
\qquad C_i=2,
$$

forces $C_{\rm total}=2p(2p-1)$, the lowest possible total Casimir. Conversely that tower lies in every pair ground channel. Thus every nonlowest quasiprimary sector obeys

$$
\mathcal H_p\ge\frac{4p+1}{9}I,
\qquad
\sum_{i<j}P_{ij}\le
\left(\binom p2-\frac{4p+1}{9}\right)I.
$$

For the Virasoro pair correction

$$
B_p=\sum_{i<j}r(C_{ij}),\qquad
r(C)=\frac{288(C-1)}{C(C-2)(C-6)},
$$

the scalar pair inequality $r(C_{ij})\le r_6I+(r_4-r_6)P_{ij}$, with $r_4=22/5$ and $r_6=29/70$, yields the sharp uniform bound

$$
B_p\le
\left[\frac{22}{5}\binom p2-\frac{31(4p+1)}{70}\right]I
$$

on every nonlowest symmetric quasiprimary sector. Equality is attained at total excitation two. That sector is one-dimensional, each pair has only relative excitations zero and two, and the Casimir addition identity gives $\mathcal H_p=(4p+1)/9$ there.

For $p=4$, this specializes to

$$
B_4\le\frac{1321}{70}I
\qquad(h\ge10).
$$

The Lee–Yang cluster bound $B_4\le87/35$ is much stronger on its smaller space, because every individual lowest-pair projector vanishes there. The general bound can be useful in less restrictive sectors, but the negative-charge anchor needed in the quartic comparison still has to be established on the relevant space.
