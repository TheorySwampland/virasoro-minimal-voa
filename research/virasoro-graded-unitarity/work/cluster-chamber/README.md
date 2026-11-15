# Fixed cluster chamber

**Status: the literal admissible-PBW chamber is refuted by an exact counterexample; the canonical Lee–Yang chamber is proved through degree four. These results await independent review.** A fixed admissible monomial section and a global-conformal Bochner section agree as filtered coordinates in the minimal quotient, but they need not give congruent restricted forms away from that quotient. The distinction is decisive here.

## Two formulations

Fix \(m\ge1\), with minimal-model parameter \(q=2m+3\). An admissible partition has parts at least two and satisfies \(\lambda_i-\lambda_{i+m}\ge2\). The literal section takes the span of these ordered PBW words in the universal vacuum module, filtered by their length, and evaluates its Shapovalov form at any real \(c\le c_{2,2m+3}\).

The canonical section instead takes the oscillator-orthogonal complement of the fixed leading cluster ideal in each symbol degree, lifts it by the real, charge-independent Bochner construction, and then forms Schur complements against its retained lower layers. At the minimal charge it models the prescribed simple-quotient filtration. Away from that charge, it is a chosen restricted subspace; quotienting by the minimal model's old null relation would not be justified.

The [canonical note](canonical/README.md) proves that the second formulation has alternating nondegenerate layers through \(p=4\) for every real \(c\le-22/5\), at \(m=1\). Arbitrary degree remains unproved. The counterexample below concerns the first formulation.

## Exact literal counterexample

Take \(m=1\), so admissibility means adjacent parts differ by at least two. Set \(c=-6\), which lies below \(c_{2,5}=-22/5\), and consider weight twenty. The entire admissible lower-length space is

\[
E_2=\operatorname{span}\{L_{-20}\Omega,
L_{-11}L_{-9}\Omega,L_{-12}L_{-8}\Omega,L_{-13}L_{-7}\Omega,
L_{-14}L_{-6}\Omega,L_{-15}L_{-5}\Omega,L_{-16}L_{-4}\Omega,
L_{-17}L_{-3}\Omega,L_{-18}L_{-2}\Omega\}.
\]

Its Gram matrix \(A\) is nondegenerate with inertia \((8,1)\). Let

\[
u=L_{-9}L_{-7}L_{-4}\Omega
+2L_{-10}L_{-6}L_{-4}\Omega
+2L_{-10}L_{-7}L_{-3}\Omega.
\]

All three cubic words are admissible. If \(e_1,\ldots,e_9\) is the displayed lower basis and \(b_i=S(e_i,u)\), define the exact orthogonal residual

\[
w=u-\sum_{i=1}^9(A^{-1}b)_i e_i.
\]

Then \(S(E_2,w)=0\), but

\[
\boxed{\quad
S(w,w)=
\frac{937382985905781898052028151773679833}
{130584361782651639924213068677730}>0.
\quad}
\]

The purported alternating chamber requires the cubic orthogonal layer to be negative definite. This positive norm disproves that assertion.

The full admissible space through length three has nineteen basis vectors. Its exact inertia is \((9,10)\), so the ten-dimensional cubic orthogonal layer has inertia \((1,9)\). The [certificate](literal-certificate.json) records the basis, Gram matrix, all lower projection coefficients, and the exact norm. The script [literal.py](literal.py) constructs them from the Virasoro commutator and checks the residual orthogonality with rational arithmetic. Reproduce it with `uv run --with python-flint python research/virasoro-graded-unitarity/work/cluster-chamber/literal.py`.

## Prescribed plane form

The literal section is not globally conformally stable, so its restricted Shapovalov inertia cannot automatically be transferred to the prescribed plane pairing. A direct calculation nevertheless gives the same counterexample for that pairing. At a common weight,

\[
B_h(a,b)=\sum_{j\ge0}\frac{S(L_1^ja,L_1^jb)}{(j!)^2}.
\]

This finite identity follows from [the global tower comparison](../form/form-reduction.md): on a descendant of order \(k\) from weight \(\Delta\), the ratio to \(S\) is the Vandermonde sum \(\sum_j\binom{k}{j}\binom{2\Delta+k-1}{j}=(2\Delta+k)_k/k!\).

For the same \(c=-6,h=20\) literal section, the lower and full \(B\)-inertias are again \((8,1)\) and \((9,10)\). Subtracting the \(B\)-orthogonal projection of the same cubic vector \(u\) onto \(E_2\) gives

\[
B(w_B,w_B)=
\frac{215352674197068812472009438291904834215214666830148756869}
{32625358108118400142343715699795062500444}>0.
\]

The plane matrix, projection coefficients, and orthogonality check are included in the same exact certificate. Thus the literal chamber fails for either form; the distinction of sections remains essential.

## Accidental restricted degeneracy

The same fixed literal subspace at \(c=-8\) has lower inertia \((8,1)\) and total inertia \((8,11)\), also recorded in the certificate. Since its Gram entries are polynomial in \(c\), at least one restricted eigenvalue crosses zero at a charge in \((-8,-6)\).

This crossing is not forced by a full-module null vector. The vacuum Kac determinant, recalled in [the supplied Virasoro source](../../input/arxiv-2507.23781v2/source/sections/sec_3_virasoro.tex), can vanish at weight twenty only at minimal charges with \((p-1)(q-1)\le20\). None lies in \([-8,-6]\). For \(p=2\), the neighboring charges are \(-22/5\) and \(-68/7\); for \(p=3\), they are \(-21/4\) and \(-44/5\). When \(p\ge4\), the weight bound forces \(q/p\le7/4\), which puts the central charge above this interval. Thus the full weight-twenty vacuum form is nondegenerate throughout the interval, while its literal admissible restriction becomes degenerate inside it.

This gives a concrete obstruction to inferring restricted nondegeneracy from nested leading ideals or from exclusion of the top directions of later minimal null vectors.

## Why the canonical result survives

Literal admissible PBW spans are not globally conformally stable off the minimal charge. For example,

\[
L_1L_{-11}L_{-9}\Omega
=12L_{-10}L_{-9}\Omega+10L_{-11}L_{-8}\Omega,
\]

and the first word is inadmissible. There is no universal relation that removes it. Bochner cluster spaces are global-conformal submodules and use different lifts. Their difference can involve inadmissible directions that become identified with retained states only in the minimal quotient.

At the same \(c=-6,h=20\), the proved canonical chamber has inertia \((8,11)\) through length three; its ten-dimensional cubic layer is negative definite. This rules out any real congruence between these two restricted forms at that charge, even though both sections represent the same quotient filtration at \(c=-22/5\).

The surviving all-degree question must therefore specify the canonical section and prove its nondegeneracy independently. A representation or monotonicity argument for that section is still needed beyond the established finite filtration range.
