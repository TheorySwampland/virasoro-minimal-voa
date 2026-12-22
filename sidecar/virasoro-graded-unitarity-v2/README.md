# Graded unitarity of the (2,q) Virasoro minimal VOAs, second edition

This directory holds the second edition of the paper on Atlas problem 28. The first edition, in [virasoro-graded-unitarity](../virasoro-graded-unitarity/), stays as it was.

* `tex/en/` and `tex/zh/` are the English paper, which is the baseline, and the Chinese paper. Each has its own single-language sources and builds alone: in either folder run `latexmk -xelatex paper-en.tex` or `latexmk -xelatex paper-zh.tex`. The sources start from the single-language split of the first edition; corrections are applied as exact replacements reviewed by the coordinator.
* `mapping.md` and `comparison.md` relate the statements to their proofs, versions and prior work. [NOTICE.md](NOTICE.md) and `license/` keep the attribution and the licenses of the formal dependencies.
* The full statement of the problem is proved in Lean and accepted by the pinned Comparator in [virasoro-graded-unitarity-lean](https://github.com/TheorySwampland/virasoro-minimal-voa--lean/tree/main/research/virasoro-graded-unitarity-lean), at commit `08155a7ecef45207a471db47d4ee79a17296b27b`. The first edition's Lean files remain in the history of that edition.
