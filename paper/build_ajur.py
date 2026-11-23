"""
Build the AJUR-format manuscript.

Style read from ajuronline.org/uploads/AJUR_style.pdf on 2026-11-23:

    Garamond throughout - 16 bold title, 10 body, 8 in tables and figures
    margins 1 inch top and bottom, 0.75 inch left and right
    single-spaced, left-aligned, no indents, no page numbering
    section headings bold ALL CAPS, unnumbered; subsections mixed case italic
    required order: ABSTRACT, KEYWORDS, INTRODUCTION, METHODS AND PROCEDURES,
      RESULTS, DISCUSSION, CONCLUSIONS, ACKNOWLEDGMENTS, REFERENCES,
      ABOUT STUDENT AUTHOR, PRESS SUMMARY
    no first person; numbers under ten spelled out

    ~/miniforge3/envs/clintox/bin/python3 paper/build_ajur.py

Writes paper/ajur/manuscript_ajur.docx and .pdf, then reports every style rule
it could not satisfy automatically.
"""

from pathlib import Path
import re
import shutil
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refs as refmod

PAPER = Path(__file__).resolve().parent
OUT = PAPER / "ajur"
FIGROOT = PAPER.parent / "figures"
PANDOC = shutil.which("pandoc") or str(Path(sys.executable).parent / "pandoc")
TECTONIC = str(Path(sys.executable).parent / "tectonic")

FIGURES = [
    ("Sensitivity to dataset construction",
     "publication_dataset_cleaning_sensitivity.png",
     "Mean AUPRC before and after removing contradictory structure-label "
     "pairs, under random and scaffold-grouped validation. Error bars are "
     "standard deviations across fifty evaluations."),
    ("Stereochemical encoding",
     "publication_chirality_sensitivity.png",
     "Achiral against chirality-aware Morgan fingerprints under the same "
     "XGBoost protocol. The benefit is larger under scaffold-separated "
     "evaluation."),
    ("Locked held-out performance",
     "locked_test_auprc_with_bootstrap_ci.png",
     "Locked held-out AUPRC. The dashed line is CT_TOX prevalence. XGBoost "
     "intervals are stratified test-set bootstraps; GINE values are means "
     "over twenty-one seeds shown with the observed seed range."),
    ("Calibration and error analysis",
     "toxicity_positive_similarity_false_negatives.png",
     "Maximum Tanimoto similarity to the training set for detected against "
     "missed toxic compounds, under both validation strategies."),
    ("Reproducibility of the locked graph-network result",
     "gine_locked_seed_variance.png",
     "Reruns of the locked GINE protocol against the value originally "
     "reported. Every classical result in this study is unaffected: those "
     "models are deterministic."),
]

FONT = "Garamond"
BODY_PT = 10
TITLE_PT = 16
SMALL_PT = 8


def section(path: Path, name: str) -> str:
    """Body of a section file, minus its H1 and any author note."""
    text = path.read_text()
    out, in_note, skipped = [], False, False
    for line in text.splitlines():
        if not skipped and line.startswith("# "):
            skipped = True
            continue
        if line.lstrip().startswith("> **Author note."):
            in_note = True
            continue
        if in_note:
            if line.lstrip().startswith(">"):
                continue
            in_note = False
        out.append(line)
    body = "\n".join(out).strip()
    body = re.sub(r"(?m)^---\s*$", "", body)
    # AJUR subsections are mixed case italic and unnumbered
    body = re.sub(r"(?m)^## \d+(?:\.\d+)*\s+(.+)$", r"### *\1*", body)
    body = re.sub(r"(?m)^## (.+)$", r"### *\1*", body)
    return f"# {name}\n\n{body}"


def insert_figures(md: str) -> str:
    """Place each figure at the end of the subsection it belongs to."""
    for n, (anchor, filename, caption) in enumerate(FIGURES, start=1):
        pat = re.compile(rf"(^### \*{re.escape(anchor)}\*$)(.*?)(?=^#{{1,3}} |\Z)",
                         re.S | re.M)
        m = pat.search(md)
        if not m:
            print(f"  figure {n}: anchor not found - {anchor}")
            continue
        block = (f"\n\n![]({FIGROOT / filename}){{width=6.2in}}\n\n"
                 f"**Figure {n}.** {caption}\n\n")
        md = md[:m.end(2)].rstrip() + block + md[m.end(2):]
    return md


def part(text: str, heading: str) -> str:
    m = re.search(rf"(?m)^## {re.escape(heading)}\s*$\n(.*?)(?=^## |\Z)",
                  text, re.S)
    return m.group(1).strip() if m else ""


def main():
    OUT.mkdir(exist_ok=True)
    aj = (PAPER / "ajur_sections.md").read_text()

    title = " ".join(part(aj, "TITLE").split())
    pieces = [
        f"# {title}",
        part(aj, "AUTHORS"),
        "# ABSTRACT", part(aj, "ABSTRACT"),
        "# KEYWORDS", part(aj, "KEYWORDS"),
        section(PAPER / "01_introduction.md", "INTRODUCTION"),
        section(PAPER / "02_methods.md", "METHODS AND PROCEDURES"),
        section(PAPER / "03_results.md", "RESULTS"),
        section(PAPER / "04_discussion.md", "DISCUSSION"),
        # AJUR has no Limitations section; it belongs inside Discussion
        "### *Limitations*",
        section(PAPER / "05_limitations.md", "").lstrip("# \n"),
        "# CONCLUSIONS", part(aj, "CONCLUSIONS"),
        "# ACKNOWLEDGMENTS", part(aj, "ACKNOWLEDGMENTS"),
        "# REFERENCES", part(aj, "REFERENCES"),
        "# ABOUT STUDENT AUTHOR", part(aj, "ABOUT STUDENT AUTHOR"),
        "# PRESS SUMMARY", part(aj, "PRESS SUMMARY"),
    ]
    md = "\n\n".join(p for p in pieces if p.strip())
    md = insert_figures(md)
    md, biblio, unknown = refmod.render(md, style="ajur")
    if unknown:
        print("UNKNOWN CITATION KEYS:", unknown); sys.exit(1)
    md = md.replace("@@REFERENCES@@", biblio)
    md = re.sub(r"(?m)^---\s*$", "", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    staged = OUT / ".staged.md"
    staged.write_text(md)

    r = subprocess.run([PANDOC, str(staged), "-f", "markdown+superscript",
                        "-o", str(OUT / "manuscript_ajur.docx")],
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stderr); sys.exit(1)

    info = style_docx(OUT / "manuscript_ajur.docx")
    print("docx:")
    for k, v in info.items():
        print(f"  {k}: {v}")

    ok = make_pdf(staged, OUT / "manuscript_ajur.pdf")
    print(f"pdf: {'written' if ok else 'FAILED'}")
    staged.unlink()

    report(md)


def style_docx(path: Path) -> dict:
    import docx
    from docx.shared import Pt, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn

    d = docx.Document(str(path))

    normal = d.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(BODY_PT)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    pf = normal.paragraph_format
    pf.line_spacing = 1.0
    pf.space_after = Pt(6)
    pf.first_line_indent = Pt(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT

    seen_title = False
    for p in d.paragraphs:
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.first_line_indent = Pt(0)
        is_h1 = p.style.name.startswith("Heading 1")
        if p.style.name == "Title" or (is_h1 and not seen_title and p.text.strip()):
            # AJUR: title is Garamond 16 bold, Title Capitalization - not caps
            seen_title = True
            size = Pt(TITLE_PT)
            for r_ in p.runs:
                r_.font.bold = True
                r_.font.all_caps = False
        elif is_h1:
            size = Pt(BODY_PT)
            p.text = p.text.upper()
            for r_ in p.runs:
                r_.font.bold = True
                r_.font.all_caps = True
        else:
            size = Pt(BODY_PT)
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r_ in p.runs:
            r_.font.name = FONT
            r_.font.size = size

    # tables and their captions drop to size 8
    for t in d.tables:
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r_ in p.runs:
                        r_.font.name = FONT
                        r_.font.size = Pt(SMALL_PT)

    for s in d.sections:
        s.top_margin = s.bottom_margin = Inches(1.0)
        s.left_margin = s.right_margin = Inches(0.75)
        # AJUR: no page numbering
        for p in s.footer.paragraphs:
            p.text = ""

    d.save(str(path))

    c = docx.Document(str(path))
    s = c.sections[0]
    return {
        "font": c.styles["Normal"].font.name,
        "body_pt": c.styles["Normal"].font.size.pt,
        "line_spacing": c.styles["Normal"].paragraph_format.line_spacing,
        "margins_in": (s.top_margin.inches, s.left_margin.inches),
        "footer_empty": all(not p.text.strip() for p in s.footer.paragraphs),
        "tables": len(c.tables),
    }


def make_pdf(src: Path, out: Path) -> bool:
    base = [PANDOC, str(src), "-f", "markdown+superscript",
            "--pdf-engine", TECTONIC,
            "-V", "geometry:top=1in,bottom=1in,left=0.75in,right=0.75in",
            "-V", "fontsize=10pt",
            "-V", "linestretch=1",
            "-V", "pagestyle=empty",
            "-o", str(out)]
    # try a Garamond LaTeX package first, fall back and say so
    for extra, note in (
            (["-V", "fontfamily=ebgaramond"], "EB Garamond"),
            ([], "LaTeX default serif - Garamond unavailable")):
        r = subprocess.run(base[:-2] + extra + base[-2:],
                           capture_output=True, text=True)
        if r.returncode == 0:
            print(f"  pdf font: {note}")
            return True
    print(f"  pdf failed:\n{r.stderr[-900:]}")
    return False


def report(md: str) -> None:
    """Flag the style rules that need a human."""
    # the reference list contains author initials; judge prose only
    md = md.split("# REFERENCES")[0]
    print("\nStyle rules not satisfied automatically:")

    first_person = re.findall(r"(?i)\b(we|our|us|I)\b", md)
    counts = {}
    for w in first_person:
        counts[w.lower()] = counts.get(w.lower(), 0) + 1
    total = sum(counts.values())
    if total:
        print(f"  first person: {total} occurrences {counts}")
        print("     AJUR: 'Avoid the use of I or we in abstract and in the")
        print("     entire text.' Rewrite these impersonally.")
    else:
        print("  first person: none - compliant")

    digits = re.findall(r"(?<![\d.\-])\b([1-9])\b(?!\s*[%)\.])", md)
    print(f"  numbers under ten written as digits: ~{len(digits)}")
    print("     AJUR wants these spelled out outside of data and statistics.")

    cites = len(re.findall(r"\[citation needed", md))
    print(f"  unresolved citations: {cites}")
    print("     No numbered reference list can be built until these resolve.")

    todo = len(re.findall(r"\[TO COMPLETE", md))
    print(f"  TO COMPLETE markers: {todo}")

    print("\n  The title page DOI line is assigned by AJUR on acceptance.")


if __name__ == "__main__":
    main()
