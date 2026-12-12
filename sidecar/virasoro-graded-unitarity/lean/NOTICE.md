# Attribution and permission · 来源与许可

This is an anonymous copy for private scholarly review. The article, its translation, the problem-specific definition and the original proof code are supplied for that purpose. This package grants no new public redistribution license for those materials. Third-party terms and attribution remain in force.

本材料用于匿名学术审阅。本文、译稿、题面定义和原创证明代码均未另授公开分发许可。保留上游著作权声明、许可文本及改动说明。对外分发前应另行核定自有材料及题面切片的许可范围。

## LeanVOA

Fedor K. Popov and Leonardo Rastelli, [LeanVOA v1.1](https://github.com/Fedor-Popov/Lean_VOA/tree/faedf8eb9e3fe275d3ac09e645aac694e496e965), revision `faedf8eb9e3fe275d3ac09e645aac694e496e965`. Its [Apache License, Version 2.0](input/leanvoa/LICENSE) is included verbatim. The following files contain adaptations or closely related arguments. Original notices have been retained.

| Included source | Upstream work and attribution | Adaptation |
| --- | --- | --- |
| [Moment](Atlas28/Moment.lean) | [VirasoroWordPairing](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/VirasoroWordPairing.lean#L20-L38), copyright (c) 2026 Fedor K. Popov | Word products and adjoints in an arbitrary vacuum system, with an explicit recursion depth |
| [Shift](Atlas28/Shift.lean) | [VirasoroFiltrationTranslation](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/VirasoroFiltrationTranslation.lean), copyright (c) 2026 Leonardo Rastelli | The translation argument is used for both shifts on words in every order |
| [WordFinite](Atlas28/WordFinite.lean) | [VirasoroGrading](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/VirasoroGrading.lean), copyright (c) 2026 Fedor K. Popov | Finite alphabet and word length bounds for an arbitrary family with the given list weight |
| [Lowest](Atlas28/Lowest.lean) | [ConcreteHodgeTensor](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/ConcreteHodgeTensor.lean), copyright (c) 2026 Fedor Popov, and [TwoSeriesSocleDualCore](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesSocleDualCore.lean), copyright (c) 2026 Fedor K. Popov | Local inner product and finite spectrum arguments for a pair of forms and a negative direction |

[Projected](Atlas28/Projected.lean) also uses the Chevalley constants, adjoint labels and dual-basis weights from [AffineSl2](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/AffineSl2.lean), [AffineSl2VermaDual](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/AffineSl2VermaDual.lean) and [AffineSl2BelowCriticalCompact](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/AffineSl2BelowCriticalCompact.lean), copyright (c) 2026 Fedor K. Popov. These definitions are copied into a different namespace for the local projection argument.

[Affine](Atlas28/Affine.lean) adapts the restricted-radical argument of [AffineSl2BelowCriticalNoWall](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/AffineSl2BelowCriticalNoWall.lean#L290-L320), copyright (c) 2026 Fedor K. Popov, to a graded ambient current system. The original header refers to `output/VOA/LICENSE`. Its identical license text in this standalone copy is [input/leanvoa/LICENSE](input/leanvoa/LICENSE).

[Height](Atlas28/Height.lean) places the definitions of word statistics from [TwoSeriesInvariantsSocle](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesInvariantsSocle.lean#L278-L300) in a separate namespace. Its use of the dimension bound adapts [TwoSeriesSocleDualCore](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/TwoSeriesSocleDualCore.lean#L338-L346). Both carry copyright (c) 2026 Fedor K. Popov. The legacy path `output/VOA/LICENSE` again refers to the [included text](input/leanvoa/LICENSE).

[SugawaraSum](Atlas28/SugawaraSum.lean) adapts normal ordering, inverse form and finite index sets from [AffineSl2VOA](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/AffineSl2VOA.lean), [AffineSl2L0Cov](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/AffineSl2L0Cov.lean) and [AffineSl2BelowCriticalCompact](https://github.com/Fedor-Popov/Lean_VOA/blob/faedf8eb9e3fe275d3ac09e645aac694e496e965/VOA/Examples/AffineSl2BelowCriticalCompact.lean), copyright (c) 2026 Fedor K. Popov. The resulting argument is vector valued and works with a general cutoff and an intertwining map.

The article cites the coset transfer, strict symbol model, singular-vector estimate and current-system nondegeneracy argument. Those full library developments and the companion book are external references. This supplement does not include their source trees.

## Definition and dependency

* The [definition](ResearchAtlas/Atlas0028VirasoroGradedUnitarity/Definition.lean) is the unchanged problem-specific slice of Research Atlas Comparator at `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`. The paper cites the private Atlas problem 28 by title and revision and gives a self-contained statement. The original definition is in [Arabi Ardehali, Beem, Lemos and Rastelli](https://arxiv.org/abs/2507.23781v2). The Atlas text is not bundled.
* [Dependency inventory](license/dependency.tsv) pairs each of the nine locked packages with its revision, origin, license text and SHA-256. The Mathlib and LeanVOA license texts are identical. The [other Apache-2.0 text](license/Apache-2.0) and the [Cli MIT license](license/Cli) are retained separately. The [Lean license](license/Lean) and [Lean dependency notices](license/Lean-dependency) identify the external toolchain. The Lean license text omits one trailing blank line. No compiler or Mathlib binaries are redistributed here.
* The TeX sources call external packages and fonts by name. They contain a standard amsthm fallback. Article citations and third-party copyright names provide attribution. They do not identify the author of this review copy.
