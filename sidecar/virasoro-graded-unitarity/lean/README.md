# Lean supplement · 局部形式化

**Scope at the recorded revision.** The two word tests in Appendix A are proved directly for $Q\ge5$ when $p\le1$ at any weight, or when $h\le3$ at any length. The all-weight, all-length theorem remains a paper argument. No complete solution was accepted by Comparator in this record.

**记录范围。** 附录 A 的两项字测试对 $Q\ge5$、$p\le1$ 的全部权及 $h\le3$ 的全部步有直接证明。全参数结果仍是纸面候选。这里没有整题通过 Comparator 的记录。

The [paper map](../mapping.md) lists prerequisites, including the precise difference between the external transfer theorem and its missing affine input. The [source and license notice](NOTICE.md) covers the adapted arguments, supplied definition and third-party notices.

## Source · 源码

The thirteen files in [Atlas28](Atlas28/) and the [word definition](ResearchAtlas/Atlas0028VirasoroGradedUnitarity/Definition.lean) are byte copies at revision `6b65e3ba4cb15aa0ccd45e5a068aba60a43ddb6e`. The definition also matches the problem's fixed formulation at `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` (SHA-256 `0ef24f0930a6dd029356e55b560e7004b88a43349894a25759685fcf2fab459c`). The theorem to be solved, its placeholder and uncompiled extensions are excluded. The [entry module](Atlas28.lean) retains only the imports of the recorded entry. The [Lake file](lakefile.toml) omits the unused full VOA library target. These two packaging choices leave every proof module unchanged.

十三个证明模块逐字保留，合计 4,293 行。定义文件与固定题面一致。入口只保留原有导入，Lake 文件去掉未使用的 VOA 库目标。没有收录待解命题的占位证明或未编译的拓展。原注释中的 `interface.md` 指附录 A 与第 5 节所据手稿，式 (4)–(5) 在成稿中为式 (4.2)–(4.4)。这些手稿标识不参与构建。

* [OneMoment](Atlas28/OneMoment.lean) proves the restricted ranges above using the rational recurrence alone. Its [type and axiom transcript](evidence/OneMoment.txt) gives the exact quantifiers. The restriction $Q$ odd is unnecessary for these two ranges of the evaluator. The model theorem in the paper always has $Q$ odd.
* [Bridge](Atlas28/Bridge.lean) deduces both tests from a real vacuum realization and radial signs through the specified length at every weight. [Moment](Atlas28/Moment.lean), [State](Atlas28/State.lean), [Plane](Atlas28/Plane.lean), [Shift](Atlas28/Shift.lean) and [WordFinite](Atlas28/WordFinite.lean) establish its components.
* [Square](Atlas28/Square.lean) and [Lowest](Atlas28/Lowest.lean) give the abstract adjacent-layer identity and the choice of a negative lowest-weight direction under explicit hypotheses.
* [Projected](Atlas28/Projected.lean) combines the local arguments in a conditional sign theorem on one finite-dimensional layer. Its [type and five axiom reports](evidence/Projected.txt) are separate from the earlier audit. The projections, ambient current laws, lower-weight inequalities, singular-symbol bound and cokernel assertion for the simple quotient remain hypotheses of this theorem. At fixed $p$ its ambient form is $(-1)^p K$ on all weights, with the second slot linear. The preceding layer uses its negative. Here $U$ means one finite-dimensional layer of positive weight. See the [convention in the map](../mapping.md).

* [Affine](Atlas28/Affine.lean) constructs the filtered projections and proves the induction on weight from abstract current data. Its [full structure and five axiom reports](evidence/Affine.txt) show exactly what remains to be instantiated on the simple quotient.

* [Height](Atlas28/Height.lean) converts a rank bound into the singular-symbol gap. [SugawaraSum](Atlas28/SugawaraSum.lean) descends the contraction formula given the normal-ordered zero-mode identity and intertwining hypotheses.

## Record · 编译证据

The [successful module rows](evidence/compilation.tsv) retain UTC completion time, name and exit status from the individual build records. The SHA-256 columns identify the supplied source and log bytes. For the first eight modules these hashes were computed during packaging. The [subsequent digest rows](evidence/source.tsv) record source and original log hashes at compilation. They retain original relative prefixes `output/` and `draft/`. The packaged module paths omit them. The compiled sources were preserved byte for byte. Absolute directory prefixes were stripped from the diagnostics in `Projected.log` and `SugawaraSum.log`. Trailing spaces in diagnostics were removed in `Plane.log` and `SugawaraSum.log`. The original `Plane.log` digest was `982268d24adfa81b439cf9ae9f3eecaf7adf55a068dc3b6eeeae1b270b14f960`. All other module logs are byte copies. The logs retain deprecation and linter warnings. The [definition build](evidence/definition.log) is recorded separately. The logs are evidence of individual compilations. They do not assert a clean rebuild of this archive.

[首次联合审计记录](evidence/Audit.txt)对应 [Audit.lean](Audit.lean)，含 29 项声明的传递公理查询。[OneMoment 的四条记录](evidence/OneMoment.txt)已包含在 29 项中。[单层定号](evidence/Projected.txt)、[抽象归纳](evidence/Affine.txt)和[权重界](evidence/Height.txt)各另有五项，[Sugawara 求和](evidence/SugawaraSum.txt)另有四项。上述 48 个不同声明均只列出 `propext`、`Classical.choice`、`Quot.sound`。这不构成整题审计。打包时没有启动 Lean、重跑公理检查或运行 Comparator。逐模块编译、从零构建和原题验收是不同的证据。

The [audit transcript](evidence/Audit.txt) covers 29 declarations including the four in `OneMoment`. The [projected-layer](evidence/Projected.txt), [induction](evidence/Affine.txt) and [height](evidence/Height.txt) transcripts each add five declarations. The [Sugawara transcript](evidence/SugawaraSum.txt) adds four. Each recorded list contains only `propext`, `Classical.choice` and `Quot.sound`. The archive preserves the original evidence. No audit was rerun in packaging.

## Reproduction · 独立重现

For source and evidence integrity only, run the following from this directory. The checks require Python 3.10 or newer and the standard library. They read files and do not execute Lean.

```sh
uv run --no-project python -B ../script/check.py --lean
```

For an independent build on a separate installation with Elan, Git and access to the pinned public dependencies, the following are the entry commands from this directory. The optional second line displays the declarations and their axiom dependencies for the first nine modules. The remaining reports come from the ends of the later proof modules. Neither command checks the full problem.

```sh
lake build Atlas28
lake env lean -j1 Audit.lean
```

[Lean 4.37.0-rc1](lean-toolchain) and the [manifest](lake-manifest.json) pin Mathlib to `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` and specify all transitive dependencies. A local package override, a private repository, a prebuilt object from another toolchain and a full checkout of LeanVOA are all unnecessary. The reduced source imports Mathlib and the supplied definition. Full LeanVOA v1.1 is a separate work on Lean 4.35.0-rc3, Mathlib `b63f6e8a68d220e3b3bc4f3792bb53650d375f24`. It supplies mathematical inputs cited in the paper.

如只核对材料完整性，第一条 Python 命令会检查声明、导入关系、源码和记录摘要。后两条命令供在独立环境中实际构建与查看声明使用，所需工具链及公开依赖由本目录锁定。它们不复现完整的上游陪集定理，也不对原题作验收。
