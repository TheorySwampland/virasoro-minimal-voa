# Virasoro 极小模型 $(2,Q)$ 的分级幺正性

**Graded unitarity of the $(2,Q)$ Virasoro minimal models**

匿名审阅稿。对每个奇数 $Q\ge5$，论文提出一份覆盖全部权和全部长度的证明。所需的外部结果是 Popov 与 Rastelli 的条件陪集转移，以及他们在仿射分次商上建立的符号模型和奇异空间上界。论文中补足仿射正性的关键论证见第 4、5 节。**整题尚未经 Comparator 验收。**

Anonymous review copy. The manuscript proposes an all-weight, all-length proof for every odd $Q\ge5$. It uses the conditional coset transfer, the strict symbol model and the bound on singular vectors of Popov and Rastelli. Sections 4 and 5 address the affine positivity hypothesis. **Formal verification of the full theorem remains incomplete.**

## 阅读入口 · Reading guide

| 材料 / Document | 中文 | English |
| --- | --- | --- |
| 论文全文及参考文献 / Article with references | [PDF · 14 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [PDF · 14 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| 重要性说明 / Significance | [PDF · 2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [PDF · 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

* [证明与证据对照 / Proof map](mapping.md) identifies the exact hypotheses of Theorem 2.1 and the two paths to Lemma 3.2. The main sign argument uses (4.3), (5.2) and (5.4). The plane two-point formula is (6.1). Appendix A gives both word tests. Appendix B supplies an alternative to the model multiplicity count.
* [文献与版本 / Prior work and version record](comparison.md) distinguishes the vacuum case of Kaufmann's conjecture, a total signature, a determinant restriction, the known low-length theorem and the all-length implication. It records the public statement, the parity discrepancy and the fixed evidence behind this copy.
* [局部形式化 / Lean supplement](lean/README.md) includes source, the [direct word tests](lean/evidence/OneMoment.txt), [conditional projection result](lean/evidence/Projected.txt), [abstract induction](lean/evidence/Affine.txt) and [earlier audit](lean/evidence/Audit.txt). The word tests hold directly for $p\le1$ at every weight and for $h\le3$ at every step. The all-length application still needs the actual affine and Virasoro realizations.
* [归属与许可 / Attribution and permission](lean/NOTICE.md) records adapted code and third-party licenses. This is a private review copy with no additional public license for the article, problem-specific statement or original code.

两种语言共用数学公式、编号和[文献表](tex/reference.tex)。可从权四的例子 (1.5) 开始，再读转移定理 2.1 与仿射定理 2.2。式 (4.3) 用低权平方和排除两项都非零时的错误符号。式 (5.4) 将两个核分别归结到奇异符号和水平零模。最后式 (6.1) 把层符号传给平面型。式 (7.1) 是真空签名特征标的推论。

## 版本核对 · Review record

The review PDFs were built with XeLaTeX on TeX Live 2025. A second build in an isolated directory used the portable configuration and the amsthm fallback. Both produced the same 50 label values and 13 bibliography entries across languages, with no missing glyphs, unresolved references or overfull boxes in the final logs. In 189 bilingual passages and headings the inline mathematical expressions and citation or reference keys agree up to ordering and whitespace. The displayed mathematics is shared.

审阅版采用 2026 年 12 月 12 日 UTC 的文献核对记录。证明稿本固定在 `3b2c24f`，所附 Lean 证据固定在 `6b65e3b`。重现材料与论文的证据范围按这个版本划分。独立版本只需本目录中列入摘要的文件和摘要清单本身。

## 轻量核对 · Lightweight check

Run from the root of this copy. The scripts use Python 3.10 or newer with the standard library. The document checks use Poppler's `pdfinfo`, `pdffonts` and `pdftotext`. None of the commands below calls Lean. A system `python3 -B` can replace `uv run --no-project python -B`.

```sh
uv run --no-project python -B script/check.py
uv run --no-project python -B script/example.py
(cd output/pdf && shasum -a 256 -c SHA256SUMS)
```

[材料检查](script/check.py)对照[全目录摘要](SHA256SUMS)、[PDF 摘要](output/pdf/SHA256SUMS)、各项编译记录、传递公理清单、依赖版本、许可、双语行内公式和引用键。它只读取已有记录。用 `--lean` 可单独检查形式化材料，不需要 Poppler。

The [worked example](script/example.py) computes the two word matrices using exact fractions, Virasoro commutators and the $L_1$ action. It compares the left kernels of the full homogeneous radial matrix restricted to a set of rows and the corresponding square plane block. It also tests the sign of each successive pivot and compares both signatures with an independent series expansion of (7.1). The 108 steps for $Q=5,7,9$ and $0\le h\le10$ are illustrative. No finite calculation is an input to the general proof.

## 独立编译 · Independent typesetting

The four [TeX entries](tex/) use XeLaTeX, a common [layout](tex/style.tex) and the same mathematical source in both languages. They require TeX Live with STIX Two Text and Math, Libertinus Sans, Inconsolata, Fandol, xeCJK and the packages listed in the layout. The local theorem style is used when available. The standard amsthm fallback keeps theorem and equation numbers aligned. The bibliography is typeset directly. No external bibliography program or network access is needed once TeX is installed.

```sh
sh script/build.sh
uv run --no-project python -B script/check.py --compiled tex/.aux
```

The [build script](script/build.sh) invokes latexmk on one main file at a time and leaves the delivered PDFs untouched. To build a single file, use `sh script/build.sh <document>` with a name such as `paper-zh`. The default portable mode selects the engine and output directory explicitly. Set `TEX_MODE=native` on an installation whose latexmk configuration reads the engine directive, changes to the source directory and writes to `tex/.aux/`. On a shared macOS installation, `TEX_LOCK` may specify the path of the shared lock. Each latexmk invocation then runs under its own lock at reduced priority.

独立目录默认不读取私人 latexmk 配置。两版全文使用同一套定理和公式标签，两份说明可单读。编译结果写到 `tex/.aux/`，保留原有四份 PDF。不同的字体或工具版本可能影响分页及文件摘要。`--compiled` 检查四份编译日志、双语编号、引文、字体和导出文本。同步定位文件、编译缓存、私人路径及父仓库历史均不属于审阅材料。

## 形式化范围 · Formal status

The [component project](lean/) is independent of the parent repository. Its [reproduction instructions](lean/README.md) separate source checks from an optional build on an independent installation. The supplied snapshot contains thirteen individually compiled proof modules, the fixed definition and 48 distinct recorded axiom lists. The abstract induction uses explicit hypotheses, including a bound on singular symbols. Successful compilation and an axiom report for these declarations establish no acceptance of an unrestricted solution.

本稿的重现入口是本文件。独立移交仅需本目录清单中的文件。保留原始许可和必要学术归属。匿名稿不附内部研究记录、不需要访问私人仓库，也不要求从完整 LeanVOA 工程重新构建才能阅读或编译论文。
