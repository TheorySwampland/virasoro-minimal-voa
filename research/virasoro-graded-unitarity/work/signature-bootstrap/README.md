# Lee–Yang finite signature bootstrap

**Status: complete deduction from the existing quartic theorem, null-field lemma, and exact signature certificate; pending independent review.** At \(q=5\), the full proposition holds for every filtration degree and every conformal weight \(h\le43\). No new large Gram calculation is required. This is a finite-weight result, not an all-degree proof at every weight.

## Dimension and signature

Write \(d_{p,h}=\dim(G_p/G_{p-1})_h\). Classical freeness and the Lee–Yang FNO basis give

\[
\sum_{h\ge0}d_{p,h}x^h
=\frac{x^{p(p+1)}}{\prod_{j=1}^{p}(1-x^j)}.
\tag{1}
\]

Indeed, a length-\(p\) admissible partition has parts at least two and adjacent differences at least two. Subtracting the staircase \((2p,2p-2,\ldots,2)\) leaves an ordinary partition with at most \(p\) parts. The [cluster-quotient identification](../fermion-anchor/cluster-quotient.md) ensures these are dimensions for the specified filtration.

Let \(s_h\) be the signature, positive index minus negative index, of the full nondegenerate Shapovalov form on the simple quotient. The existing [Kent calculation](../algebraic/signature-note.md) gives exact equality

\[
s_h=\sum_{p\ge0}(-1)^p d_{p,h}
\tag{2}
\]

through weight 200 at \(q=5\). Only its coefficients through 43 are used here. This equality alone does not locate signs within a general filtration. The argument below uses the proved lower layers and the null-field nondegeneracy lemma to leave exactly one unknown orthogonal layer at each step.

## Weight below forty-two

The [all-weight quartic theorem](../quartic/lee-yang-theorem.md) proves the signs and nondegeneracy through \(G_4\). By (1), \(G_4=V_h\) for \(h<30\). For \(30\le h<42\), the only further nonzero layer is length five, and \(G_5=V_h\).

Since both the full form and its restriction to \(G_4\) are nondegenerate, the orthogonal complement \(W_{5,h}\) is defined and nondegenerate. Signature additivity and (2) give

\[
\operatorname{sig}(S|_{W_{5,h}})=-d_{5,h}.
\]

A nondegenerate Hermitian form whose signature is minus its dimension is negative definite. This proves every filtration sign through weight 41.

## Weight forty-two

All lower weights now satisfy the full proposition. The [conditional nondegeneracy lemma](../algebraic/energy-identity.md) therefore proves nondegeneracy of every \(G_p\cap V_{42}\), in particular the otherwise unproved restriction to \(G_5\).

The new length-six layer has dimension one and first occurs at weight \(6\cdot7=42\). For \(v\in W_{6,42}\), adjointness and filtration degree imply

\[
L_nv\in W_{5,42-n}\oplus W_{6,42-n}=W_{5,42-n}
\qquad(n>0).
\]

The lower length-six spaces vanish. Apply the exact Lee–Yang energy identity:

\[
2\sum_{n>0}S(L_nv,L_nv)
=-42\left(42+\frac15\right)S(v,v).
\]

The left side is nonpositive because the length-five layers are negative definite. Equality would force every \(L_nv=0\), hence \(v=0\) by simplicity. Thus \(W_{6,42}\) is positive definite.

The only layer whose sign is still unknown is \(W_{5,42}\). Subtracting the proved signatures of lengths at most four and of length six from (2) forces its signature to be \(-d_{5,42}\), so it is negative definite. No other length occurs at this weight.

## Weight forty-three

The conditional nondegeneracy lemma applies again. Formula (1) gives \(d_{6,43}=d_{6,42}=1\). Translation maps the one-dimensional length-six space at weight 42 nontrivially to weight 43, preserves the orthogonal filtration splitting, and multiplies its Shapovalov norm by \(2\cdot42>0\). Thus the entire length-six layer at weight 43 is positive definite.

Equation (2) once again leaves only length five unknown and forces it to be negative definite. This completes every filtration degree through weight 43. The [form comparison](../form/form-reduction.md) transfers all assertions to the prescribed two-point form \(B_h\) and corrected positive form \(H_h\).

## General bootstrap and limit

The argument has a useful general form. Suppose the Lee–Yang layer signs and nondegeneracy are known at all weights through length \(P\), and (2) is established through

\[
H=(P+2)(P+3)+1.
\]

Then the full proposition follows for every weight \(h\le H\). Before \((P+2)(P+3)\), at most one unproved layer, length \(P+1\), occurs. At that endpoint the length-\(P+2\) layer has its first occurrence, where the energy identity forces its sign. At the next weight it consists only of the positive-multiplier translation of that first layer. Signature additivity determines the remaining length-\(P+1\) layer throughout.

At weight 44 in the present application, a new length-six quasiprimary appears. Both lengths five and six may then carry unknown signs, and total signature can allow opposite defects to cancel. The present argument gives no sign for either new block there. An all-weight proof of (2), by itself, would not remove this obstruction.

The [extraction certificate](certificate.json) records the existing source-data hash, the required signature coefficients, and the length dimensions in this new range. It reuses the completed Kent computation rather than rerunning it.

A separate [exact weight-44 calculation](../weight-forty-four/README.md) now proves the two new corrected blocks there positive, extending the full Lee–Yang range through 44. That additional result uses a true-quotient Gram calculation; it is not a consequence of this signature bootstrap alone.
