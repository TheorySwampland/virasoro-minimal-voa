# Restricted exterior spectrum

These bounded floating-point calculations examine the structural map

\[
E_3:\operatorname{Sym}^2U\otimes U^\perp\longrightarrow
\bigwedge^3D_1\otimes\bigwedge^3D_1,
\qquad U=Z_1D_2\subset W=\operatorname{Sym}^2D_1,
\]

using the half-trace metric on \(W\) and bosonic Fock normalization. They are not computations of the full VOA Gram matrix and do not prove a uniform operator bound. The analytic result that closes the `q=9` gap is instead [the combined anchor inequality](analytic.md).

The implementation uses orthonormal matrix coordinates: an off-diagonal symmetric coordinate has entries one, and a diagonal coordinate has entry \(\sqrt2\). The tangent vector at weight \(n\) has matrix entries \(\sqrt{ij/A_n}\), where \(i+j=n\) and \(A_n=(n^3-n)/12\). A numerical orthogonal complement supplies the normal coordinates. Two equal tangent factors receive the Fock factor \(1/\sqrt2\). Multiplying the three pair-creation operators and sorting their fermion indices constructs the output matrix.

The largest squared singular values at weights `12,20,24,28,32,36` are approximately `10.5189,16.5623,17.0645,17.3617,17.5478,17.6699`. The observed approach towards `18` suggests a stronger unweighted estimate, which remains unproved.

Because the map intertwines the global conformal algebra, positive descendant norm factors preserve singular values along a tower. Subtracting the nonzero spectrum at weight `h−1` from that at weight `h` therefore isolates the new quasiprimary spectrum. The script performs this subtraction with a numerical tolerance, checking every match. The largest new odd quasiprimary squared singular values at weights `15,19,25,31` are approximately `12.3096,14.5953,14.6683,14.6787`. An odd-only bound of `15` is another unproved possibility.

The code is [spectrum.py](spectrum.py). Results are in [spectrum.jsonl](spectrum.jsonl), [spectrum-high.jsonl](spectrum-high.jsonl), and [odd-qp.jsonl](odd-qp.jsonl). Example commands:

```sh
uv run --with numpy --with scipy python research/virasoro-graded-unitarity/work/odd-quartic-gap/exterior/spectrum.py --weight 12 20 24
uv run --with numpy --with scipy python research/virasoro-graded-unitarity/work/odd-quartic-gap/exterior/spectrum.py --quasiprimary --weight 15 19 25 31
```
