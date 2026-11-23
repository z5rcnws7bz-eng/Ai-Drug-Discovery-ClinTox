"""
Convert the assembled manuscript to the formats the journal accepts.

Journal of Cheminformatics accepts DOC/DOCX, RTF or TeX/LaTeX, and requires
editable source - a PDF alone is rejected. It also requires double-line
spacing and line and page numbering, which pandoc does not apply on its own,
so the .docx is post-processed here.

    ~/miniforge3/envs/clintox/bin/python3 paper/convert_manuscript.py

Outputs, alongside the Markdown:
    manuscript_jcheminform.docx
    manuscript_jcheminform.tex

Run build_manuscript.py first; this converts whatever that produced.
"""

from pathlib import Path
import re
import shutil
import subprocess
import sys

PAPER = Path(__file__).resolve().parent
SRC = PAPER / "manuscript_jcheminform.md"
DOCX = PAPER / "manuscript_jcheminform.docx"
TEX = PAPER / "manuscript_jcheminform.tex"

PANDOC = shutil.which("pandoc") or str(Path(sys.executable).parent / "pandoc")


def preprocess(text: str) -> str:
    """Make the Markdown render cleanly, without changing any wording."""
    # build comment is for the repository, not for an editor
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    # horizontal rules separate sections in the repo; headings do that in print
    text = re.sub(r"(?m)^---\s*$", "", text)
    # pandoc superscript, so affiliation markers survive into .docx
    text = re.sub(r"<sup>(.*?)</sup>", r"^\1^", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def run_pandoc(src: Path, out: Path, extra: list[str]) -> None:
    cmd = [PANDOC, str(src), "-f", "markdown+superscript", "-o", str(out), *extra]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"pandoc failed for {out.name}:\n{r.stderr}")
        sys.exit(1)
    if r.stderr.strip():
        print(f"  pandoc notes for {out.name}: {r.stderr.strip()[:200]}")


def apply_journal_formatting(path: Path) -> dict:
    """Double-line spacing, continuous line numbers, page numbers in footer."""
    import docx
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    from docx.shared import Pt

    d = docx.Document(str(path))

    # double-line spacing on every paragraph style that carries body text
    for style_name in ("Normal",):
        st = d.styles[style_name]
        st.paragraph_format.line_spacing = 2.0
        st.paragraph_format.space_after = Pt(0)
    for p in d.paragraphs:
        p.paragraph_format.line_spacing = 2.0

    # The repo file labels the front matter with "## Title" and "## Authors"
    # so it reads well as Markdown. A submission should not carry those
    # labels: promote the title itself and drop the label paragraphs.
    paras = d.paragraphs
    for i, p in enumerate(paras):
        if p.style.name.startswith("Heading") and p.text.strip() == "Title":
            for nxt in paras[i + 1:]:
                if nxt.text.strip():
                    nxt.style = d.styles["Title"]
                    break
            p._element.getparent().remove(p._element)
            break
    for p in d.paragraphs:
        if p.style.name.startswith("Heading") and p.text.strip() == "Authors":
            p._element.getparent().remove(p._element)
            break

    sect = d.sections[0]
    sect_pr = sect._sectPr

    # continuous line numbering, every line, restarting only at the document
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), "1")
    ln.set(qn("w:restart"), "continuous")
    ln.set(qn("w:distance"), "360")
    sect_pr.append(ln)

    # page number, centred in the footer
    footer_p = sect.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer_p.add_run()
    for el, attrs, text in (
        ("w:fldChar", {"w:fldCharType": "begin"}, None),
        ("w:instrText", {"xml:space": "preserve"}, " PAGE "),
        ("w:fldChar", {"w:fldCharType": "end"}, None),
    ):
        e = OxmlElement(el)
        for k, v in attrs.items():
            e.set(qn(k), v)
        if text:
            e.text = text
        run._r.append(e)

    d.save(str(path))

    check = docx.Document(str(path))
    xml = check.sections[0]._sectPr.xml
    return {
        "paragraphs": len(check.paragraphs),
        "tables": len(check.tables),
        "line_numbering": "lnNumType" in xml,
        "double_spaced": check.styles["Normal"].paragraph_format.line_spacing == 2.0,
        "page_field": "PAGE" in check.sections[0].footer.paragraphs[0]._p.xml,
    }


def main():
    if not SRC.exists():
        print(f"missing {SRC.name}; run build_manuscript.py first")
        sys.exit(1)

    staged = PAPER / ".manuscript_clean.md"
    staged.write_text(preprocess(SRC.read_text()))

    print("Converting:")
    run_pandoc(staged, DOCX, [])
    run_pandoc(staged, TEX, ["--standalone"])
    staged.unlink()

    print("\nApplying journal formatting to .docx")
    info = apply_journal_formatting(DOCX)
    for k, v in info.items():
        print(f"  {k}: {v}")

    tex = TEX.read_text()
    has_class = "\\documentclass" in tex
    n_sections = len(re.findall(r"\\section\{", tex))
    n_tables = len(re.findall(r"\\begin\{longtable\}|\\begin\{table\}", tex))
    print("\n.tex checks:")
    print(f"  standalone document: {has_class}")
    print(f"  sections: {n_sections}")
    print(f"  tables: {n_tables}")

    for f in (DOCX, TEX):
        print(f"\n{f.name}: {f.stat().st_size / 1024:.0f} KB")

    print("\nNOTE: no TeX distribution is installed on this machine, so the "
          ".tex has NOT been compiled. Compile it before relying on it.")


if __name__ == "__main__":
    main()
