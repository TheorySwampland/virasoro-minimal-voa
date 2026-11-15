# All-weight quartic positivity at sufficiently negative charge

**Status: complete argument with exact finite certificates, pending independent review.** The universal vacuum Virasoro module has nondegenerate length restrictions and layer signs \((-1)^p\) for every real \(c\le-232/11\), every weight, and \(p\le4\). Therefore the specified proposition holds through degree four for every odd \(q\ge11\), at every weight, after passing to the simple quotient.

## Uniform raw estimate

The [tail and finite-prefix proof](../../volterra-bound/kernel/README.md) establishes

\[
R_3(h)<2\quad(h\ge12),\qquad R_4(h)<41/4\quad(h\ge20),
\]

for the raw two-fermion maps on full quasiprimary symbol spaces. Odd-weight maps vanish. The three smaller cubic channels, evaluated by the same exact [scalar formula](../../volterra-bound/scalar/README.md), are

\[
R_3(6)=\frac{1152}{35},\qquad
R_3(8)=\frac{21296}{2625},\qquad
R_3(10)=\frac{234}{77}.
\]

They are all less than \(33\). Thus \(R_3<33\) on every cubic channel. Because the maps intertwine the positive global representations, their norm bounds extend from quasiprimaries to their whole translation towers.

The quadratic normal map has squared norm at most \(\eta_4=12/5\) in the pair-space metric \(\frac12\operatorname{Tr}\). The precursor orthogonality in the [quadratic-correction proof](../../volterra-bound/correction/README.md), now used without any clustering restriction, therefore gives the quartic four-fermion estimate

\[
\|v_{[4]}\|^2\le P g_4(v,v),
\qquad
P=6\left(4\frac{33}{2}+3\left(\frac{12}{5}\right)^2\right)
=\frac{12492}{25}.
\]

Likewise, the six-fermion estimate on the full quartic symbol space is

\[
\|v_{[6]}\|^2\le24\binom42\eta_4,g_4(v,v)
=\frac{1728}{5}g_4(v,v).
\]

These are unrestricted bounds. In particular no Lee–Yang ideal is used in this theorem.

## Quadratic subtraction

At an even quasiprimary weight \(h\ge20\), normalize the quadratic vector to have oscillator norm one. Its two- and four-fermion magnitudes and signed norm satisfy

\[
n_h\le\frac8{3927},\qquad \tau_h<4,\qquad
a_h=\tau_h-n_h\ge\frac{1490744}{373065}.
\]

The exact Schur identity in the correction note consequently bounds the combined two- and four-fermion contribution below by

\[
-\frac{\left(\sqrt{41}+\sqrt{(8/3927)(12492/25)}\right)^2}
{1490744/373065}>-14.
\]

For an exact verification, put

\[
b=\frac{33312}{32725},\qquad
d=14\frac{1490744}{373065}-41-b=\frac{2361361}{169575}>0.
\]

Then

\[
d^2-164b=\frac{8530530820331}{316312486875}>0,
\]

which is precisely the required square-root comparison. Adding the negative six-fermion estimate and discarding the positive eight-fermion part gives

\[
Q(-2)>-\left(14+\frac{1728}{5}\right)I
=-\frac{1798}{5}I.
\]

Here \(Q\) is the quartic form after quadratic subtraction and \(g_4=I\). At odd weights the quadratic line and two-fermion part are absent, so the same weaker estimate also holds.

## Charge comparison above weight nineteen

The [general pair estimate](../comparison/pair-bound.md) is \(\mathcal R_4\preceq1321I/70\) on every nonlowest quartic quasiprimary sector, in particular at all \(h\ge20\). The [two-anchor identity](../comparison/README.md) and ordinary \(c=1\) positivity give, for \(t=-c\ge232/11\),

\[
Q(-t)\succeq\frac{t(t+1)}6
\left[6(t-2)\left(t+1-\frac{1321}{70}\right)-\frac{1798}{5}\right]I.
\]

The bracket is increasing on this range. At its left endpoint it equals

\[
\frac{312354}{847}-\frac{1798}{5}=\frac{5552}{605}>0.
\]

Thus the quartic form is strictly positive after quadratic subtraction. The cubic layer is strictly negative throughout this charge interval by the inequalities in the [cubic proof](../../degree-three/theorem.md), so its subsequent Schur subtraction adds a positive-semidefinite correction. This proves the desired quartic sign at every quasiprimary weight \(h\ge20\).

## Finite low-weight part

The [low-weight certificate](finite/certificate.json), with [its derivation and scope](finite/README.md), covers \(0\le h\le19\) and \(1\le p\le4\). It generates the restricted determinant polynomials exactly and checks that every factor has coefficients of one sign and a nonzero constant after

\[
c=-\frac{232}{11}-x.
\]

Consequently none vanishes for \(x\ge0\). The diagonal oscillator limit as \(c\to-\infty\) fixes the initial inertia, and continuity throughout the root-free interval proves the required signs. All 80 determinant records and 369 factor occurrences are present. This certificate supplies only the finite low-weight part; the preceding analytic bounds cover all larger weights.

## Quotient and scope

The lower-degree restrictions are nondegenerate throughout this interval by the same cubic proof. Combining them with the quartic Schur result and positive translation multipliers proves the universal-module statement at every weight. The intersection of any such restricted space with the full Shapovalov radical is contained in its restricted radical, hence is zero. The result therefore passes to the simple quotient. The [two-point comparison](../../form/form-reduction.md) gives precisely the form required by the problem.

Since \(-c_q\ge-c_{11}=232/11\) for every odd \(q\ge11\), these are all included. The theorem does not cover \(q=5,7,9\) by this charge interval; \(q=5\) has its [separate quartic proof](../lee-yang-theorem.md). No statement about degree five or higher follows.
