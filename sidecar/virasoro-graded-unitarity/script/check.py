"""Read-only integrity, cross-language and typesetting checks. Never invokes Lean."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LEAN = ROOT / "lean"
PDF = ROOT / "output/pdf"
NAMES = ("paper-zh", "paper-en", "significance-zh", "significance-en")
DEFINITION = LEAN / "ResearchAtlas/Atlas0028VirasoroGradedUnitarity/Definition.lean"
FIXED_DEFINITION = "0ef24f0930a6dd029356e55b560e7004b88a43349894a25759685fcf2fab459c"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def checked_file(root, name):
    path = root / name
    require(not path.is_symlink() and path.resolve().is_relative_to(root), name)
    require(path.is_file(), name)
    return path


def hashes(path):
    names = set()
    for line in path.read_text().splitlines():
        expected, name = line.split("  ", 1)
        require(name not in names, f"Duplicate file {name}")
        names.add(name)
        require(digest(checked_file(path.parent, name)) == expected, f"Changed file {name}")
    print(f"{len(names)} digests match {path.relative_to(ROOT)}")
    return names


def records(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def lean_record():
    require(digest(DEFINITION) == FIXED_DEFINITION, "Word definition differs from the fixed statement")
    entries = records(LEAN / "evidence/compilation.tsv")
    modules = {p.stem for p in (LEAN / "Atlas28").glob("*.lean")}
    require({row["module"] for row in entries} == {"Atlas28." + m for m in modules}, "Module inventory")
    require(len(entries) == len(modules), "Duplicate compilation record")
    for row in entries:
        src = LEAN / (row["module"].replace(".", "/") + ".lean")
        log = LEAN / "evidence" / (src.stem + ".log")
        require(row["exit_status"] == "0" and "error:" not in log.read_text(), src.name)
        require(digest(src) == row["source_sha256"] and digest(log) == row["log_sha256"], src.name)
    for line in (LEAN / "evidence/source.tsv").read_text().splitlines():
        time, source, hashed, original_log = line.split("\t")
        name = Path(source).stem
        rec = next(row for row in entries if row["module"] == "Atlas28." + name)
        require((time, hashed) == (rec["utc"], rec["source_sha256"]), source)
        if name not in ("Projected", "SugawaraSum"):
            require(original_log == rec["log_sha256"], name)
    pending = ["Atlas28"]
    reached = set()
    while pending:
        name = pending.pop()
        if name in reached:
            continue
        reached.add(name)
        data = checked_file(LEAN, name.replace(".", "/") + ".lean").read_text()
        require(not re.search(r"(?m)^\s*(?:sorry|admit|axiom)\b", data), name)
        for dep in re.findall(r"(?m)^(?:public )?import ([\w.]+)", data):
            if not dep.startswith("Mathlib."):
                pending.append(dep)
    expected = {"Atlas28." + name for name in modules}
    expected.update({"Atlas28", "ResearchAtlas.Atlas0028VirasoroGradedUnitarity.Definition"})
    require(reached == expected, "Local import closure")
    inspected = set()
    for title, source, count in [
        ("Audit", "Audit.lean", 29),
        ("OneMoment", "Atlas28/OneMoment.lean", 4),
        ("Projected", "Atlas28/Projected.lean", 5),
        ("Affine", "Atlas28/Affine.lean", 5),
        ("Height", "Atlas28/Height.lean", 5),
        ("SugawaraSum", "Atlas28/SugawaraSum.lean", 4),
    ]:
        requested = set(re.findall(r"(?m)^#print axioms ([\w.]+)", (LEAN / source).read_text()))
        transcript = (LEAN / "evidence" / (title + ".txt")).read_text()
        reports = re.findall(r"'([\w.]+)' depends on axioms:\s*\[([^\]]*)\]", transcript)
        require(len(reports) == count and {x for x, _ in reports} == requested, title)
        for label, items in reports:
            normalized = re.sub(r"\.\{[^}]+\}", "", items)
            require(set(map(str.strip, normalized.split(","))) == {"propext", "Classical.choice", "Quot.sound"}, label)
        inspected.update(requested)
    require(len(inspected) == 48, "Unique reported declarations")
    packages = {x["name"]: x for x in json.loads((LEAN / "lake-manifest.json").read_text())["packages"]}
    notices = records(LEAN / "license/dependency.tsv")
    require(set(packages) == {x["package"] for x in notices}, "Dependency inventory")
    for row in notices:
        data = packages[row["package"]]
        require((data["url"], data["rev"]) == (row["origin"], row["revision"]), data["name"])
        require(digest(checked_file(LEAN, row["license"])) == row["sha256"], row["license"])
    print(f"{len(modules)} proof modules, {len(inspected)} recorded axiom lists, {len(packages)} dependencies")


def group(text, start):
    require(text[start] == "{", text[start:start + 15])
    depth = 0
    for i in range(start, len(text)):
        if i and text[i - 1] == "\\":
            continue
        depth += (text[i] == "{") - (text[i] == "}")
        if not depth:
            return text[start+1:i], i + 1
    raise ValueError("Unclosed language argument")


def mathematical_items(part):
    math = Counter(re.sub(r"\s+", "", x) for x in re.findall(r"\$([^$]+)\$", part))
    refs = Counter(re.findall(r"\\(?:eqref|ref|cite|sect|app|upfile|voasource|href)(?:\[[^]]*\])?\{([^}]+)\}", part))
    return math, refs


def bilingual():
    count = 0
    for f in sorted((ROOT / "tex").glob("*.tex")):
        s = f.read_text()
        for hit in re.finditer(r"\\bi\{", s):
            chinese, pos = group(s, hit.end() - 1)
            while s[pos] in "% \t\n\r":
                pos += 1
            english, _ = group(s, pos)
            cn, en = mathematical_items(chinese), mathematical_items(english)
            line = s.count("\n", 0, hit.start()) + 1
            for a, b in zip(cn, en):
                require(a == b, f"{f.name} line {line}, mismatched items {a-b} and {b-a}")
            count += 1
    print(f"{count} paired passages agree on inline formulas and reference keys")


def logs(directory):
    summaries = {}
    for name in NAMES:
        aux = (directory / (name + ".aux")).read_text()
        log = (directory / (name + ".log")).read_text()
        problems = re.findall(r"(?m)^.*(?:Warning:|Overfull |Underfull |Missing character:|Undefined control sequence|^! ).*$", log)
        require(not problems, (name, problems))
        require("Output written on" in log, "Missing final output in " + name)
        labels = re.findall(r"(?m)^\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux)
        require(len(labels) == len(dict(labels)), "Duplicate label in " + name)
        citations = re.findall(r"(?m)^\\citation\{([^}]+)\}", aux)
        bibliography = dict(re.findall(r"(?m)^\\bibcite\{([^}]+)\}\{([^}]+)\}", aux))
        require({key for keys in citations for key in keys.split(",")} == set(bibliography), "Bibliography " + name)
        summaries[name] = dict(labels), Counter(citations), bibliography
    for kind in ("paper", "significance"):
        require(summaries[kind + "-en"] == summaries[kind + "-zh"], "Bilingual numbering in " + kind)
    labels, _, bib = summaries["paper-en"]
    require(labels.get("thm:main") == "1.1" and labels.get("eq:tests") == "A.2", "Main references")
    print(f"Four clean logs, {len(labels)} shared labels and {len(bib)} bibliography entries")


def output(*command):
    return subprocess.check_output(command, text=True)


def inspect_pdf(directory):
    urls = {}
    for name in NAMES:
        path = directory / (name + ".pdf")
        info = output("pdfinfo", path)
        require(not re.search(r"(?m)^Author:\s*\S", info), name + " author")
        require("A4" in info, name + " page size")
        text = output("pdftotext", "-layout", path, "-")
        require("??" not in text and "\ufffd" not in text, name + " missing text")
        require(not re.search(r"file:/|/(?:Users|home|private/tmp)/|[A-Za-z]:\\", info + text), name + " local data")
        pages = [p for p in text.split("\f") if p.strip()]
        require(len(pages) == int(re.search(r"(?m)^Pages:\s+(\d+)", info).group(1)), name + " empty page")
        require(all(len(p.strip()) >= 350 for p in pages), name + " very short page")
        if name.startswith("significance"):
            require(len(pages) == 2, "The note should occupy two pages")
        require(("匿名审阅稿" if name.endswith("zh") else "Anonymous review draft") in info, name)
        fonts = output("pdffonts", path).splitlines()[2:]
        require(fonts and all(f.split()[-5] == "yes" for f in fonts), name + " font embedding")
        links = {line.split()[-1] for line in output("pdfinfo", "-url", path).splitlines()[1:] if line.strip()}
        require(links and all(link.startswith("https://") for link in links), name + " external links")
        urls[name] = links
        print(f"{name}  {len(pages)} pages, {len(fonts)} embedded fonts, {len(links)} distinct URLs")
    for kind in ("paper", "significance"):
        require(urls[kind + "-en"] == urls[kind + "-zh"], "Different sources in " + kind)


def internal_links():
    count = 0
    for file in [*ROOT.glob("*.md"), *LEAN.glob("*.md")]:
        for link in re.findall(r"\]\(([^)\s]+)\)", file.read_text()):
            if link.startswith(("https://", "http://", "#")):
                continue
            name, _, fragment = link.partition("#")
            dest = (file.parent / unquote(name)).resolve()
            require(dest.is_relative_to(ROOT) and dest.exists(), f"{file.name} -> {link}")
            if fragment.startswith("L"):
                lines = [int(x) for x in re.findall(r"L(\d+)", fragment)]
                require(lines and max(lines) <= len(dest.read_text().splitlines()), link)
            count += 1
    print(f"{count} local links resolve")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", action="store_true", help="inspect the Lean records only")
    parser.add_argument("--compiled", type=Path, metavar="DIR", help="also compare TeX logs and PDFs in DIR")
    options = parser.parse_args()
    lean_record()
    if options.lean:
        return
    bilingual()
    internal_links()
    if options.compiled:
        logs(options.compiled)
        inspect_pdf(options.compiled)
    files = hashes(ROOT / "SHA256SUMS")
    required = {"output/pdf/" + name + ".pdf" for name in NAMES}
    require(required <= files, "Missing review copy")
    hashes(PDF / "SHA256SUMS")
    inspect_pdf(PDF)


if __name__ == "__main__":
    main()
