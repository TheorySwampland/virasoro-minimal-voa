# Positive-half cohomology of the second layer

Status: an exact algebraic computation determines $H^1(\mathfrak n_+,E_2)_h$ at weights $8$ through $14$. In particular, it is nonzero at weight $12$ and vanishes at weights $13,14$. This confirms that a proposed upper support bound of twelve would be sharp, but these finite calculations alone do not prove vanishing at every higher weight. No actual metric or positivity computation is used. The result remains subject to independent review.

## Module and convention

Let $s=z_1+z_2$, $t=z_1z_2$, and write the dual Yang–Lee second-layer space as

$$
E_{2,w}^*=\Delta(z)^2\mathbb C[s,t]_{w-6},
\qquad \deg s=1,\quad\deg t=2.
$$

Use the ordered monomial basis $s^{d-2b}t^b$, $0\le b\le\lfloor d/2\rfloor$, where $d=w-6$. State coordinates below are in the **dual basis** to these polynomial monomials; they must not be read as the coefficients of the same polynomial.

Set $p_0=2$, $p_1=s$, and $p_n=sp_{n-1}-tp_{n-2}$. The transpose of the positive mode is the algebraic operator

$$
A_n^\vee=p_{n+1}\partial_s+tp_n\partial_t+
\left[(n+5)p_n+\sum_{i=1}^{n-1}p_ip_{n-i}\right].
$$

Transposing its finite homogeneous matrix gives $A_n:E_{2,w}\to E_{2,w-n}$. The positive-half bracket is $[A_n,A_m]=(n-m)A_{n+m}$.

## Gauge and equation

A degree-$h$ one-cochain has components $v_n\in E_{2,h-n}$ and satisfies

$$
A_nv_m-A_mv_n=(n-m)v_{n+m}.
$$

At the displayed weights, the map $A_1:E_{2,h}\to E_{2,h-1}$ is surjective, checked exactly. Every class can therefore be gauged to $v_1=0$. The $(1,n)$ equation then fixes

$$
v_n=\frac{(-1)^{n-2}}{(n-2)!}A_1^{n-2}v_2,
\qquad n\ge2.
$$

The two displayed relation matrices acting on $v_2\in E_{2,h-2}$ are

$$
F_5=A_1^3+6A_2A_1+6A_3,
$$

$$
F_7=3A_1^5+20A_2A_1^3+120A_5.
$$

The first is also $A_1^3+6A_1A_2+12A_3$, because $[A_1,A_2]=-A_3$. This agrees with the adjoint operator appearing in the separate $Z_{23}$ composition.

The computation does **not** rely on an unproved presentation claim that these two relations generate all positive-half constraints. At each requested weight it also imposes every pair equation with $1\le n<m$ and $h-n-m\ge6$, and checks that its kernel equals $\ker F_5\cap\ker F_7$. All other pair equations land in zero spaces. Thus the finite cochain kernel is the full one.

Residual coboundaries preserving $v_1=0$ are exactly

$$
v_2\in A_2(\ker A_1|_{E_{2,h}}).
$$

The code checks that this image lies in the full cocycle kernel and quotients it by exact linear algebra.

## Result

| Weight $h$ | Dimension of $v_2$ space | Rank $F_5$ | Joint rank $F_5,F_7$ | Cocycle dimension | Residual coboundary rank | $\dim H^1$ |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | 1 | 0 | 0 | 1 | 1 | 0 |
| 9 | 1 | 0 | 0 | 1 | 0 | 1 |
| 10 | 2 | 0 | 0 | 2 | 1 | 1 |
| 11 | 2 | 1 | 1 | 1 | 0 | 1 |
| 12 | 3 | 1 | 1 | 2 | 1 | 1 |
| 13 | 3 | 2 | 3 | 0 | 0 | 0 |
| 14 | 4 | 2 | 3 | 1 | 1 | 0 |

Weights below eight contribute no gauged $v_2$ space. At weight seven, the only possible $v_1$ is removed by the nonzero one-dimensional $A_1$ map; still lower weights are empty. Hence there is no lower support omitted by the table. The uncomputed range above fourteen is not inferred from it.

Representatives of the four nonzero classes can be chosen with the following primitive integer $v_2$ coordinates:

| $h$ | Dual monomial basis at weight $h-2$ | $v_2$ |
| --- | --- | --- |
| 9 | $s$ | $(1)$ |
| 10 | $s^2,t$ | $(1,0)$ |
| 11 | $s^3,st$ | $(20,13)$ |
| 12 | $s^4,s^2t,t^2$ | $(167,88,0)$ |

Every higher component $v_n$ is fixed by the recurrence and saved explicitly in [result.json](result.json).

## Weight twelve and its successor

At weight twelve,

$$
F_5=\begin{pmatrix}1056&-2004&300\end{pmatrix},
$$

and $F_7$ has zero target. The vector $(167,88,0)$ is in the kernel. The residual coboundary line has representative

$$
\left(-\frac{332}{165},-\frac{154}{45},-\frac{142}{9}\right),
$$

so the displayed class is not a coboundary. Its nonzero higher components are

$$
v_3=(-975,-704),\quad
v_4=(2492,2464),\quad
v_5=(-4172),\quad
v_6=(6258).
$$

At weight thirteen, stacking $F_5$ and $F_7$ gives a square matrix of determinant $-33078481920$, so every normalized cocycle vanishes. At weight fourteen the common kernel is one-dimensional and equals the residual coboundary line. These two calculations distinguish a genuine edge class at twelve from the extra apparent classes left by imposing $F_5$ alone.

## Scope

This calculation concerns the algebraic module $E_2$ and the positive-half cocycle equations. It is distinct from the actual-metric $Z_{nm}$ spanning calculation and does not identify its cokernel without an additional argument. It also does not prove compatibility of a selected Riccati metric branch. Its role is to discriminate the proposed cohomological cutoff and to provide exact edge representatives for an analytic continuation argument.

## Reproduction

Run from the repository root:

```sh
uv run --with sympy python research/virasoro-graded-unitarity/work/half-witt-rank/cohomology/compute.py --weight 8 9 10 11 12 13 14
```

[compute.py](compute.py) stores all relation matrices, the full pair constraints, cocycle kernels, residual coboundaries, and representatives. [certificate.json](certificate.json) records exact success and the data hash. The calculation completed with exit code zero; no process remains running.
