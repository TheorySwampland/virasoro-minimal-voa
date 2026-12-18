# Pathspace connection

> Local paper files are available in this directory at commit `ba4c7c21285a`.

The vacuum case of Kaufmann’s 1994 filtered-sign conjecture is the Shapovalov-form version of the present problem. This identification gives an older mathematical formulation and a concrete construction target; it does not settle the conjecture.

## Source

Ralph M. Kaufmann, *Pathspace Decompositions for the Virasoro Algebra and its Verma Modules*, [arXiv:hep-th/9405041v1](https://arxiv.org/abs/hep-th/9405041v1), published in *International Journal of Modern Physics A* 10 (1995), 943–962, DOI [10.1142/S0217751X95000462](https://doi.org/10.1142/S0217751X95000462).

The version-locked author source was retrieved from `https://arxiv.org/src/hep-th/9405041v1` on 2026-11-15 and decompressed to [kaufmann-1994.tex](https://arxiv.org/src/hep-th/9405041v1). Its SHA-256 is `1dde9ffef6220e70e8313a6318395013bc521884083cda965d0bee4a0019b086`. The compressed download is [kaufmann-1994-source.gz](https://arxiv.org/src/hep-th/9405041v1).

Kaufmann §3.2 filters each energy space by Virasoro word length. An admissible pathspace representation is an orthogonal, filtration-compatible identification with the FNO path basis. The Main Conjecture in §4.2 assigns sign `(-1)^k` to the orthogonal component of length `k`. Section 4.1 reports computations through `V_{32,5}` for `(2,5)`, through `V_{15,5}` for odd `q<35`, and length-two quasiprimary calculations through energy 200. These are finite calculations, not an all-weight theorem.

## Identification

This paragraph is our deduction from the definitions. Write `L_n^K` for Kaufmann’s convention and `L_n` for the present one. His bracket is obtained by the substitution `L_n^K=L_{-n}`. His lowest weight `h_0=0` is our vacuum module. His filtration at energy `n` and length `k` therefore consists of ordered words in `L_{-m}`, with at most `k` factors and total mode number `n`.

Words ending in `L_{-1}` kill the vacuum. Commuting an `L_{-1}` to the right only replaces two factors by one through

\[
[L_{-1},L_{-m}]=(m-1)L_{-(m+1)}.
\]

Consequently allowing `L_{-1}` does not enlarge the filtered subspace: Kaufmann’s `\widetilde V_{n,k}` equals the present `G_kV_q\cap V_{q,n}`. The FNO difference condition describes a basis compatible with this filtration, rather than a different filtration.

Let `S` be the normalized Shapovalov form. Since `S` is nondegenerate on the simple quotient, the existence of orthogonal splittings at every filtration step is equivalent to nondegeneracy of every restriction. Indeed a nondegenerate restriction has its usual direct orthogonal complement; conversely an orthogonal direct-sum decomposition of a nondegenerate finite-dimensional space has nondegenerate summands. Thus Kaufmann’s admissibility condition is precisely the first conclusion of the `S` formulation. His alternating definiteness is precisely its second conclusion. The bridge to the specified two-point form `B` is the filtration-preserving global-conformal comparison in [the form reduction](../form/form-reduction.md).

The total signature-character identity alone is weaker: it does not locate positive and negative directions inside the prescribed filtration.

## Follow-up

Rösgen–Varnhagen, [arXiv:hep-th/9501005v3](https://arxiv.org/abs/hep-th/9501005v3), §3 after Eq. (3.5), explicitly identifies construction of `L_2` compatible with its pathspace `su(1,1)` action as the remaining proof step. Section 5 reiterates that its formula is unknown. This supplies a route, not an automatic completion from the known global conformal action.

Recknagel, [arXiv:hep-th/9612178v1](https://arxiv.org/abs/hep-th/9612178v1), §2.3 near Eq. (2.22), distinguishes the positive path metric from the Shapovalov metric and says a closed all-energy formula for the latter is unavailable.

A targeted search of Kaufmann’s citations and the terms “admissible pathspace” and “signature characters” did not locate a later proof or refutation. This is a bounded search result. In particular, Foda–Zhu, [arXiv:1912.01896](https://arxiv.org/abs/1912.01896), uses path combinatorics for refined character formulae without proving the filtered-sign assertion.

## Construction gap

The global conformal algebra controls the norm ratios along each quasiprimary descendant string, but leaves the initial norm of each quasiprimary direction unconstrained. Thus positive discrete-series models for each string do not determine the relative Shapovalov signs between strings or between particle-number sectors. In a path construction, `L_{\pm2}` must connect these sectors while satisfying the full Virasoro commutator and adjoint relations. A solution of only the `L_0,L_{\pm1}` relations cannot prove the needed signs. No explicit sector-connecting operator with a uniform positivity argument was obtained in this batch.
