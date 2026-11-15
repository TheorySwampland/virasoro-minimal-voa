# Translation extends the frontier to weight twenty-five

At \(q=7\), the full proposition holds for every filtration degree through weight 25. The new weight-25 conclusion follows from the [exact weight-24 result](README.md), translation, the all-weight quartic theorem, and the existing signature data. It requires no further Gram calculation. The deduction awaits independent review.

## Top length and dimension

The \(q=7\) FNO admissibility condition is \(m_j+m_{j+1}\le2\). At length six, the unique minimum-weight partition is

\[
(6,6,4,4,2,2),\qquad h=24.
\]

At weight 25 the unique length-six admissible partition is

\[
(7,6,4,4,2,2).
\]

The distance-two gap condition shows uniqueness directly: increasing a lower part of the minimum partition by one violates that gap; increasing one of the equal top parts gives the displayed partition. Length seven first occurs at weight \(8+6+6+4+4+2+2=32\). Thus

\[
\dim(G_6/G_5)_{24}=\dim(G_6/G_5)_{25}=1,
\qquad G_6V_{7,25}=V_{7,25}.
\tag{1}
\]

## Positive translated line

Let \(0\ne v\in W_{6,24}\). The exact weight-24 Schur certificate proves \(S(v,v)>0\). This is the first weight of length six. Since \(L_1v\in G_5V_{7,23}\), and for every \(z\) in that nondegenerate space

\[
S(L_1v,z)=S(v,L_{-1}z)=0,
\]

one has \(L_1v=0\). Translation therefore gives

\[
S(L_{-1}v,L_{-1}v)=48S(v,v)>0.
\tag{2}
\]

For every \(z\in G_5V_{7,25}\), filtration preservation by \(L_1\) gives

\[
S(L_{-1}v,z)=S(v,L_1z)=0.
\tag{3}
\]

The full Shapovalov form on the simple module at weight 25 is nondegenerate. Its positive line \(\mathbb CL_{-1}v\) therefore has a nondegenerate orthogonal complement of codimension one. By (1) and (3), this complement is exactly \(G_5V_{7,25}\). This proves the otherwise unknown nondegeneracy of \(G_5\), without using a parameter-seven analogue of the Lee–Yang energy identity.

## Remaining length

The [quartic theorem](../q7-even-sector/theorem.md) already proves every restriction through \(G_4\) nondegenerate with the required signs. Its orthogonal complement in the now nondegenerate \(G_5V_{7,25}\) is therefore defined and nondegenerate.

The existing [Kent/FNO certificate](../algebraic/signature-note.md) gives the exact total signature at weight 25. After subtracting the known signatures of lengths at most four and the positive one-dimensional length-six line, it leaves

\[
\operatorname{sig}(S|_{W_{5,25}})=-\dim W_{5,25}.
\]

Hence the length-five layer is negative definite. Together with (2), this proves every filtration sign and nondegeneracy at weight 25. The [filtered comparison](../form/form-reduction.md) transfers the result to the prescribed two-point form.

The earlier argument and exact calculation cover every weight through 24, so the complete parameter-seven range is now \(h\le25\). At weight 26, the length-six symbol space has a new quasiprimary component; the translated-line argument alone does not determine it. No conclusion at that next weight is asserted here.
