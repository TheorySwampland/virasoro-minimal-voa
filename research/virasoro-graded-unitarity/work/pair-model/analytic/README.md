# Three-particle integral reduction

Status: the disk-automorphism reduction and response identities below are exact. The reported response moments are exploratory numerical estimates. A simple bounded three-particle correction has the required sign and approximately the required magnitude, but it is not an identified Shapovalov density.

## Orbit integral

Let \(f\) be a homogeneous, translation-invariant polynomial in three variables, of degree \(D=h-6\). The relevant example is \(f=\Delta^2q\), with \(q\) a symmetric polynomial in centered coordinates. Consider the product Bergman measure

\[
\prod_{i=1}^3(1-|z_i|^2)^2\frac{dA(z_i)}\pi
\]

times any density depending only on the three pseudohyperbolic distances. Use

\[
z_1=a,\qquad z_2=\frac{a+u}{1+\overline a u},\qquad
z_3=\frac{a+v}{1+\overline a v}.
\]

The three pair invariants become independent of \(a\):

\[
x_{12}=\frac{1-|u|^2}{|u|^2},\qquad
x_{13}=\frac{1-|v|^2}{|v|^2},\qquad
x_{23}=\frac{(1-|u|^2)(1-|v|^2)}{|u-v|^2}.
\]

Translation invariance and homogeneity give

\[
f(z_1,z_2,z_3)
=(1-|a|^2)^D
f\!\left(0,\frac{u}{1+\overline a u},\frac{v}{1+\overline a v}\right).
\]

After all Jacobians, the integral over the common disk position is

\[
\int_{\mathbb D}(1-|a|^2)^{2h-2}
F_f(\overline a;u,v)\overline{F_g(\overline a;u,v)}\frac{dA(a)}\pi,
\]

where

\[
F_f(t;u,v)=
\frac{f(0,u/(1+tu),v/(1+tv))}{(1+tu)^4(1+tv)^4}.
\]

Writing \(F_f(t)=\sum_{n\ge0}G_{f,n}t^n\), angular and beta integration give the exact positive expansion

\[
\frac{1}{2h-1}\sum_{n\ge0}\frac{n!}{(2h)_n}
G_{f,n}(u,v)\overline{G_{g,n}(u,v)}.
\tag{1}
\]

The remaining measure is \((1-|u|^2)^2(1-|v|^2)^2dA(u)dA(v)/\pi^2\), multiplied by the invariant density. Simultaneous rotation invariance lets one take \(u\ge0\) real, leaving three real integration variables. Formula (1) applies to a same-weight matrix block; it does not assert that \(f\) transforms as a scalar under a general Möbius transformation.

For the weight-twelve primary \(f=\Delta^2\),

\[
F_f(t;u,v)=\frac{u^2v^2(u-v)^2}{(1+tu)^8(1+tv)^8}.
\]

More generally, if \(f(0,u,v)=\sum c_{kl}u^kv^l\), then

\[
G_{f,n}=(-1)^n\sum_{k,l}c_{kl}u^kv^l
\sum_{r+s=n}\frac{(k+4)_r(l+4)_s}{r!s!}u^rv^s.
\]

This reduction removes sampling noise from the common disk position, but near the boundary the series may converge slowly. The direct five-real-variable scrambled-Sobol method used in the parent computation is therefore still a reasonable first test.

## Connected positive correction

Set \(\eta_{ij}=1-\tau_{ij}\), with \(\tau_{ij}\) the squared pseudohyperbolic distance, and define

\[
J=\eta_{12}\eta_{13}\eta_{23}
=\frac{\prod_i(1-|z_i|^2)^2}
{\prod_{i<j}|1-z_i\overline z_j|^2}.
\]

Then \(0\le J\le1\), and \(J\) tends to zero when one point approaches the disk boundary while the other two are fixed. Thus

\[
W_3^{(\theta)}=\kappa_3\prod_{i<j}K(x_{ij})(1+\theta J),
\qquad\theta\ge0,
\tag{2}
\]

is a positive, bounded relative correction that preserves this boundary cluster behavior. The factor in parentheses cannot be absorbed into a product of identical functions of individual pair distances.

For a test polynomial \(f\), write \(I_f\) for its pair-product squared norm and

\[
E_f[J]=\frac{\int |f|^2J\prod K(x_{ij})\,d\mu}{I_f}.
\]

For a cross entry replace \(|f|^2\) by \(f\overline g\); this is a normalized signed moment, not a probability expectation. Under the exponential correction \(e^{\epsilon J}\),

\[
\left.\frac{d}{d\epsilon}\log\frac{I_f(\epsilon)}{I_{\Delta^2}(\epsilon)}\right|_{\epsilon=0}
=E_f[J]-E_{\Delta^2}[J].
\tag{3}
\]

For (2), the finite response is exact:

\[
\frac{I_f(\theta)/I_{\Delta^2}(\theta)}{I_f(0)/I_{\Delta^2}(0)}
=\frac{1+\theta E_f[J]}{1+\theta E_{\Delta^2}[J]}.
\tag{4}
\]

If the normalized uncorrected prediction exceeds the desired norm ratio by a factor \(R\), the unique linear-factor fit is

\[
\theta=\frac{R-1}{E_{\Delta^2}[J]-R E_f[J]},
\]

provided the denominator is nonzero. This fitting identity is not evidence that the fitted density equals the full metric.

## Exploratory response

Four independently scrambled Sobol replicates, each with \(2^{18}\) samples and seeds 20261200 through 20261203, gave the following mean normalized moments. The code used the parent [pair test](../test_pair.py), its Legendre-weight interpolation table, and its exact Bergman control variate; the interpolation error at its 41 probes was about \(1.12\times10^{-10}\).

Let \(u=\sum_{i<j}(z_i-z_j)^2\) and \(v=\prod_i(\sum_jz_j-3z_i)\).

| Entry | Mean normalized \(J\) moment | Difference from weight twelve |
| --- | ---: | ---: |
| \(\Delta^2,\Delta^2\), weight 12 | 0.0174373243170 | 0 |
| \(\Delta^2u,\Delta^2u\), weight 14 | 0.00959571617587 | -0.00784160814116 |
| \(\Delta^2u^3,\Delta^2u^3\), weight 18 | 0.00358839576751 | -0.0138489285495 |
| \(\Delta^2u^3,\Delta^2v^2\), weight 18 | 0.00260335570269 | -0.0148339686143 |
| \(\Delta^2v^2,\Delta^2v^2\), weight 18 | 0.00145839240613 | -0.0159789319109 |

All responses have the sign needed to lower the pair-product prediction relative to the weight-twelve normalization. A coefficient near \(2/3\) removes most of the observed discrepancy in all these entries. The parent computation is responsible for the refined correction test and its uncertainty; no exact value of the coefficient is inferred here.

## Triangular overlap

A second bounded three-point invariant, if a one-parameter \(J\) correction is inadequate, is the real part of

\[
\mathcal B_3=
\frac{\prod_i(1-|z_i|^2)}
{(1-z_1\overline z_2)(1-z_2\overline z_3)(1-z_3\overline z_1)}.
\]

It obeys

\[
|\mathcal B_3|^2=J,\qquad
2\operatorname{Re}\mathcal B_3
=\eta_{12}\eta_{13}+\eta_{12}\eta_{23}+\eta_{13}\eta_{23}-J.
\tag{5}
\]

To derive the second identity, set \(z_1=0,z_2=u,z_3=v\) with a disk automorphism and expand the denominator. Since each product of two \(\eta\)'s is at least \(J\), (5) gives \(\operatorname{Re}\mathcal B_3\ge J\ge0\). Also \(|\mathcal B_3|\le1\). This invariant vanishes in the same one-point boundary limit. It is a natural triangle term to compare with a three-stress-tensor connected contraction, but that identification has not been derived.
