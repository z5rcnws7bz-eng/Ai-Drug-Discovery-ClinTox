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
PANDOC = shutil.which("pandoc") or "/Users/romano/miniforge3/envs/clintox/bin/pandoc"

FIGURES = [
    ("Sensitivity to dataset construction", "revision_curation_ap.png",
     "Full-dataset curation sensitivity for XGBoost. Bars show mean average precision and error bars show standard deviations across fifty dependent fold scores. Evaluation membership changes between datasets."),
    ("Stereochemical encoding", "revision_chirality_ap.png",
     "Mean average precision with achiral and chirality-aware fingerprints on matching full-dataset folds. The difference between the two strategy-specific improvements was not formally tested."),
    ("Saved partition internal evaluations", "revision_saved_partition_ap.png",
     "Saved-partition internal evaluations after development reuse. Left: XGBoost point estimates and conditional 95% stratified-bootstrap intervals. Right: GINE CPU means and observed ranges over twenty-one seeds; these ranges are not confidence intervals. Dashed lines indicate prevalence."),
    ("Probability accuracy and error analysis", "toxicity_positive_similarity_false_negatives.png",
     "Development-validation analysis of achiral XGBoost, showing maximum training-set similarity for detected and missed positives at threshold 0.50. Each point is a positive validation molecule. These are not the final chirality-aware model predictions."),
    ("Reproducibility of the graph network", "revision_gine_variability.png",
     "Exploratory GINE repetitions on saved evaluation partitions. Each dot is one run, horizontal bars show means, and crosses mark the original single-run MPS estimates. CPU seeds varied; MPS repeats held seed 42 fixed."),
    ("Proposed target specific extension", "revision_herg_ribbon_context.png",
     "Experimental hERG biological assembly from PDB 5VA2, shown as ribbons in side and channel-axis views. Colors distinguish subunits and do not encode prediction confidence. The deposited structure is a truncated experimental construct. This is context for proposed future work: no protein features or docking were used in the CT_TOX models."),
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
        m = pat.search(md, md.index("# RESULTS"))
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

    print("PDF is exported from this styled DOCX using the bundled document renderer.")
    staged.unlink()
    # One layout source: PDF is exported from the fully styled Word file.
    renderer = Path("/Users/romano/.codex/plugins/cache/openai-primary-runtime/documents/26.1119.11507/skills/documents/render_docx.py")
    qa = PAPER.parent / "work" / "ajur_render"
    rr = subprocess.run([sys.executable, str(renderer), str(OUT / "manuscript_ajur.docx"),
                         "--output_dir", str(qa), "--emit_pdf"], capture_output=True, text=True)
    if rr.returncode:
        raise RuntimeError(rr.stdout + rr.stderr)
    shutil.copy2(qa / "manuscript_ajur.pdf", OUT / "manuscript_ajur.pdf")
    print(f"PDF exported from DOCX; review page images in {qa}")

    report(md)


def style_docx(path: Path) -> dict:
    import docx
    from docx.shared import Pt, Inches, RGBColor
    from docx.oxml import OxmlElement
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn

    d = docx.Document(str(path))

    normal = d.styles["Normal"]
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.font.name = FONT
    normal.font.size = Pt(BODY_PT)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    pf = normal.paragraph_format
    pf.line_spacing = 1.0
    pf.space_after = Pt(6)
    pf.first_line_indent = Pt(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT

    for st in d.styles:
        if st.type == 1:
            st.font.name = FONT
            st.font.color.rgb = RGBColor(0, 0, 0)
            if st.name.startswith("Heading"):
                st.paragraph_format.keep_with_next = True
                st.paragraph_format.space_before = Pt(10)
                st.paragraph_format.space_after = Pt(5)
    seen_title = False
    for p in d.paragraphs:
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.first_line_indent = Pt(0)
        if p.text.strip().startswith("Figure "):
            p.paragraph_format.keep_together = True
            p.paragraph_format.space_after = Pt(8)
        if p._p.xpath('.//w:drawing'):
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        is_h1 = p.style.name.startswith("Heading 1")
        if p.style.name == "Title" or (is_h1 and not seen_title and p.text.strip()):
            # AJUR: title is Garamond 16 bold, Title Capitalization - not caps
            seen_title = True
            p.style = d.styles["Title"]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(10)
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
            if not p._p.xpath('.//w:drawing'):
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r_ in p.runs:
            r_.font.name = FONT
            r_.font.color.rgb = RGBColor(0, 0, 0)
            r_.font.size = Pt(8) if p.text.strip().startswith("Figure ") else size

    table_captions = [
        "Analysis datasets after molecular auditing", "Full-dataset classical model comparison",
        "Training-set similarity in the original development-validation partitions",
        "Dataset-curation sensitivity", "Chirality sensitivity on matching folds",
        "Nested GINE development results", "Saved-partition internal evaluations",
        "Final XGBoost confusion counts at threshold 0.50", "Final XGBoost probability accuracy",
        "Original GINE estimate and CPU seed distribution", "Conditional paired-bootstrap model differences",
    ]
    from docx.text.paragraph import Paragraph
    for ti, t in enumerate(d.tables):
        t.autofit = False
        cap_el = OxmlElement("w:p")
        t._tbl.addprevious(cap_el)
        cap = Paragraph(cap_el, t._parent)
        cap.text = f"Table {ti+1}. {table_captions[ti]}"
        cap.paragraph_format.keep_with_next = True
        cap.paragraph_format.space_before = Pt(7)
        cap.paragraph_format.space_after = Pt(4)
        for run in cap.runs:
            run.font.name = FONT; run.font.size = Pt(8); run.font.bold = True
        props = t._tbl.tblPr
        borders = OxmlElement("w:tblBorders")
        for edge in ["top", "left", "bottom", "right", "insideH", "insideV"]:
            el = OxmlElement("w:"+edge)
            for key, val in [("val","single"),("sz","4"),("color","D9D9D9")]:
                el.set(qn("w:"+key),val)
            borders.append(el)
        props.append(borders)
        for ri, row in enumerate(t.rows):
            if ri == 0:
                rep = OxmlElement("w:tblHeader"); row._tr.get_or_add_trPr().append(rep)
            cant = OxmlElement("w:cantSplit"); row._tr.get_or_add_trPr().append(cant)
            for cell in row.cells:
                tcPr = cell._tc.get_or_add_tcPr()
                shade = OxmlElement("w:shd"); shade.set(qn("w:fill"), "EDEFF2" if ri==0 else "FFFFFF"); tcPr.append(shade)
                margins = OxmlElement("w:tcMar")
                for side in ["top","left","bottom","right"]:
                    e = OxmlElement("w:"+side); e.set(qn("w:w"),"70"); e.set(qn("w:type"),"dxa"); margins.append(e)
                tcPr.append(margins)
                cell.vertical_alignment = 1
                for p in cell.paragraphs:
                    p.paragraph_format.space_after = Pt(1)
                    p.paragraph_format.space_before = Pt(1)
                    p.paragraph_format.keep_with_next = ri == 0
                    for run in p.runs:
                        run.font.name = FONT; run.font.size = Pt(SMALL_PT)
                        run.font.color.rgb = RGBColor(0,0,0)
                        if ri == 0: run.font.bold = True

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
