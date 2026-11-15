# Actual half-Witt rank

Status: exact focused calculations find no cokernel in five selected later layers, and the degree-two spanning statement is proved analytically at every later weight. The calculations use actual lower-layer contravariant metrics, not the exterior reference as an adjoint metric. Neither result proves the general higher-degree spanning statement or compatibility of the positive Riccati branch. The results await independent review.

## Question

Use the notation of the [positive-half constraint](../reference-energy/half-witt.md). On the Yang–Lee associated-graded layer $E_{p,h}$, consider

$$
Z_{nm}=-E_mA_{-n}+E_nA_{-m}+(n-m)E_{n+m},
\qquad n,m>0.
$$

The negative same-length modes are defined by the actual corrected lower metric:

$$
A_{-n}:E_{r,w}\to E_{r,w+n},\qquad
A_{-n}=H_{r,w+n}^{-1}A_n^tH_{r,w}.
$$

Every metric used here has smaller weight than the target layer. The creation maps are multiplication by $x_n$, $n\ge2$, and the known positive same-length action is

$$
A_n(x_{a_1}\cdots x_{a_r})
=\sum_{a_i\ge n+2}(a_i+n)
x_{a_1}\cdots x_{a_i-n}\cdots x_{a_r}.
$$

Translation is $Dx_a=(a-1)x_{a+1}$. The images with one index equal to one already span $DE_{p,h-1}$, so the new question is the rank of the $n,m\ge2$ images modulo translation. Positive-half cyclicity of the $A_n$ is not substituted for this question.

## Exact quotient implementation

The coordinates are the FNO gap-two monomials in the actual length-graded quotient. A nonadmissible monomial is reduced using the faithful pure exterior map and its positive reference Gram matrix. This use of the reference is only a coordinate-solving device: its exact kernel is the cluster ideal, so the resulting coordinates are those of the quotient monomial. The adjoints $A_{-n}$ instead use the actual $H_{r,w}$ matrices throughout.

Actual lower metrics are read from existing saved Schur matrices when the coordinates agree; otherwise the required FNO Schur matrix is constructed from Virasoro commutators. Their signs are not retested. [metric.json](metric.json) records every actual metric used and its provenance.

[rank.py](rank.py) includes all unordered pairs $2\le n<m$ for which $E_{p-1,h-n-m}$ is nonzero. The reverse ordered pair gives the negative map, and equal indices give zero. It computes the rank of the joint matrix consisting of translation followed by every $Z_{nm}$ block. A nonzero cokernel would be retained explicitly as exact dual vectors.

## Focused result

The selected even higher-degree blocks have two new quasiprimary classes, so they discriminate surjectivity on a multiplicity space rather than merely a scalar line. One additional odd-weight control, $(p,h)=(3,15)$, uses already recorded lower metrics and checks the first odd new quasiprimary class; no parity-specific defect occurs there.

| $(p,h)$ | Target dimension | Translation rank | New quasiprimary dimension | New $Z$ rank modulo translation | Cokernel |
| --- | --- | --- | --- | --- | --- |
| $(2,8)$ | 2 | 1 | 1 | 1 | 0 |
| $(3,18)$ | 7 | 5 | 2 | 2 | 0 |
| $(3,15)$ | 3 | 2 | 1 | 1 | 0 |
| $(4,24)$ | 5 | 3 | 2 | 2 | 0 |
| $(5,34)$ | 5 | 3 | 2 | 2 | 0 |

The complete matrices and all pair images are in [rank.jsonl](rank.jsonl). More strongly, **$Z_{23}$ alone supplies every missing class in each displayed block**. [witness.py](witness.py) selects square full-rank submatrices from $[D\;Z_{23}]$ and records their nonzero exact determinants in [witness.json](witness.json).

The selected $Z_{23}$ source words are:

| Target | Source words in $E_{p-1,h-5}$ |
| --- | --- |
| $(2,8)$ | $(3)$ |
| $(3,18)$ | $(8,5)$, $(9,4)$ |
| $(3,15)$ | $(6,4)$ |
| $(4,24)$ | $(9,6,4)$, $(9,7,3)$ |
| $(5,34)$ | $(11,8,6,4)$, $(11,9,6,3)$ |

Only the three actual lower metrics $H_{p-1,h-5}$, $H_{p-1,h-3}$, and $H_{p-1,h-2}$ are needed for these compact witnesses. No current-layer metric $H_{p,h}$ is used to determine the rank. The degree-five example is therefore a new structural calculation using known degree-four data, rather than a repetition of the existing degree-five positivity check.

## All-weight degree-two lemma

For $p=2$, the stronger $Z_{23}$ statement can be proved at every later weight. On the one-particle basis vector $x_w$, the actual metric is

$$
H_{1,w}=\frac{11}{30}w(w^2-1),
$$

so

$$
A_{-n}x_w=a_n(w)x_{w+n},
\qquad
a_n(w)=\frac{(w+2n)w(w^2-1)}{(w+n)((w+n)^2-1)}.
$$

At even $h\ge8$, put $w=h-5\ge3$. Then

$$
Z_{23}x_w=-a_2(w)x_3x_{w+2}
+a_3(w)x_2x_{w+3}-x_5x_w.
$$

For $a+b=h$, moving translations from the first factor to the second gives

$$
[x_ax_b]=(-1)^{a-2}\binom{h-4}{a-2}[x_2x_{h-2}]
\quad\text{modulo }DE_{2,h-1}.
$$

Consequently

$$
\boxed{\quad
[Z_{23}x_w]=
\left((w+1)a_2(w)+a_3(w)+\binom{w+1}{3}\right)
[x_2x_{h-2}].
\quad}
$$

Every term in the coefficient is positive for $w\ge3$. The class on the right is nonzero and spans the translation quotient at every even $h\ge6$: its dual is the symmetric translation-invariant polynomial $(z_1-z_2)^{h-4}$ in the gap-two dual ideal, whose coefficient pairing with $x_2x_{h-2}$ is nonzero. At odd weights the translation quotient is zero. It follows that

$$
DE_{2,h-1}+\operatorname{im}Z_{23}=E_{2,h}
\qquad(h>6),
$$

interpreting absent source spaces as zero. Since translation itself is spanned by the $Z_{1m}$ images, the full $Z$-image space is the entire degree-two layer at every weight above its first weight six. At weight six the new layer is the ground line and the $Z$ images vanish, as required by the separate boundary argument.

## Third-order composition

The finite witnesses suggest focusing on $Z_{23}$ in higher degree, but no general surjectivity is inferred. There is an exact useful factorization modulo translation. The relations

$$
[D,E_n]=(n-1)E_{n+1},\qquad [D,A_{-2}]=A_{-3}
$$

give

$$
\boxed{\quad
Z_{23}\equiv E_2\left(2DA_{-2}-A_{-2}D+\frac16D^3\right)
=E_2\left(A_{-2}D+2A_{-3}+\frac16D^3\right)
\pmod D.
\quad}
$$

Thus the remaining rank problem concerns a specific projected creation map composed with a third-order operator on the preceding length. Its actual-metric adjoint is exactly

$$
\left(2DA_{-2}-A_{-2}D+\frac16D^3\right)^*
=\frac16\left(A_1^3+6A_1A_2+12A_3\right),
$$

using $[A_1,A_2]=-A_3$. This composition statement must not be replaced by an unproved exactness assertion for a simpler three-term complex. In particular, dimensions can leave a kernel in the latter even when the displayed composition is onto the required quotient.

General higher-degree surjectivity and compatibility of the positive Riccati solution with the linear half-Witt equations remain separate unresolved statements. These finite full-rank examples do not prove either one.

The separate [metric-free cohomology calculation](cohomology/README.md) finds one-dimensional $H^1(\mathfrak n_+,E_2)_h$ at $h=9,10,11,12$ and zero at the neighboring tested weights $8,13,14$. It checks every finite pair cocycle equation, not only the third-order relation. This gives an explicit nonzero edge class at twelve; identifying its role in the actual $Z$-image problem still requires the additional cohomological argument.

## Reproduction

Run from the repository root:

```sh
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/half-witt-rank/rank.py --block 3:18 2:8 4:24 5:34 3:15
uv run --with python-flint==0.9.0 --with sympy python research/virasoro-graded-unitarity/work/half-witt-rank/witness.py
```

The rank runs completed successfully, with no cokernel to extract in the selected blocks. All execution sessions returned exit code zero; no process remains running.
