"""
Produce a submission package in the standard undergraduate-journal format.

Formatted to Maneto (Temple's undergraduate research journal) requirements,
read from https://tuljournals.temple.edu/index.php/maneto/submitresearch
on 2026-11-23:

    12 pt Times New Roman, 1 inch margins, double-spaced
    .doc or .docx
    abstract approximately 100-300 words
    figures as separate JPEG files, 150-300 dpi, well labelled
    blind review

These are also the generic conventions of most undergraduate research
journals, so the output is reusable if Maneto is not the destination.

    ~/miniforge3/envs/clintox/bin/python3 paper/convert_maneto.py

Writes into paper/maneto/:
    manuscript_maneto.docx / .pdf            with the author block
    manuscript_maneto_blinded.docx / .pdf    for blind review
    figures/Figure_N_*.jpg                   300 dpi, separate files
"""

from pathlib import Path
import re
import shutil
import subprocess
import sys

PAPER = Path(__file__).resolve().parent
ROOT = PAPER.parent
SRC = PAPER / "manuscript_jcheminform.md"
OUT = PAPER / "maneto"
FIGDIR = OUT / "figures"

PANDOC = shutil.which("pandoc") or str(Path(sys.executable).parent / "pandoc")
TECTONIC = str(Path(sys.executable).parent / "tectonic")

# The figures the manuscript's argument actually rests on.
FIGURES = [
    ("publication_dataset_cleaning_sensitivity.png",
     "Effect of conflicting-label removal on toxicity prediction"),
    ("publication_chirality_sensitivity.png",
     "Effect of stereochemical fingerprint encoding"),
    ("locked_test_auprc_with_bootstrap_ci.png",
     "Locked held-out AUPRC with uncertainty"),
    ("gine_locked_seed_variance.png",
     "Reruns of the locked GINE protocol against the reported value"),
    ("toxicity_positive_similarity_false_negatives.png",
     "Training-set similarity of detected versus missed toxic compounds"),
]

AUTHOR_LINES = [
    "Jace E. Roman", "Temple University, Philadelphia", "jace.roman@temple.edu",
    "Corresponding author", "ORCID",
]


def prepare(text: str, blind: bool) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"(?m)^---\s*$", "", text)
    text = re.sub(r"<sup>(.*?)</sup>", r"^\1^", text)
    # "Title" and "Authors" are repo labels, not manuscript content
    text = re.sub(r"(?m)^## Title\s*$", "", text)
    text = re.sub(r"(?m)^## Authors\s*$", "", text)
    if blind:
        kept = []
        for line in text.splitlines():
            if any(a in line for a in AUTHOR_LINES):
                continue
            kept.append(line)
        text = "\n".join(kept)
        text = text.replace("## Authors\n", "")
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def make_docx(src_md: Path, out: Path) -> dict:
    r = subprocess.run([PANDOC, str(src_md), "-f", "markdown+superscript",
                        "-o", str(out)], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr); sys.exit(1)

    import docx
    from docx.shared import Pt, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn

    d = docx.Document(str(out))

    normal = d.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    # east-asian font name must be set too or Word may substitute
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.paragraph_format.line_spacing = 2.0
    normal.paragraph_format.space_after = Pt(0)

    for style in d.styles:
        try:
            if style.type is not None and style.font is not None:
                style.font.name = "Times New Roman"
        except Exception:
            pass

    for p in d.paragraphs:
        p.paragraph_format.line_spacing = 2.0
        for run in p.runs:
            run.font.name = "Times New Roman"
            if run.font.size is None:
                run.font.size = Pt(12)

    for section in d.sections:
        section.top_margin = section.bottom_margin = Inches(1)
        section.left_margin = section.right_margin = Inches(1)
        footer = section.footer.paragraphs[0]
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER

    d.save(str(out))

    chk = docx.Document(str(out))
    s = chk.sections[0]
    return {
        "font": chk.styles["Normal"].font.name,
        "size_pt": chk.styles["Normal"].font.size.pt,
        "line_spacing": chk.styles["Normal"].paragraph_format.line_spacing,
        "margins_in": (s.top_margin.inches, s.left_margin.inches),
        "paragraphs": len(chk.paragraphs),
    }


def make_pdf(src_md: Path, out: Path) -> bool:
    cmd = [PANDOC, str(src_md), "-f", "markdown+superscript",
           "--pdf-engine", TECTONIC,
           "-V", "geometry:margin=1in",
           "-V", "fontsize=12pt",
           "-V", "fontfamily=mathptmx",      # Times for pdfLaTeX
           "-V", "linestretch=2",            # double spacing
           "-V", "colorlinks=true",
           "-o", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(f"  PDF failed:\n{r.stderr[-1500:]}")
        return False
    return True


def export_figures() -> list:
    from PIL import Image
    FIGDIR.mkdir(parents=True, exist_ok=True)
    made = []
    for i, (name, caption) in enumerate(FIGURES, start=1):
        src = ROOT / "figures" / name
        if not src.exists():
            print(f"  missing figure: {name}")
            continue
        slug = re.sub(r"[^a-z0-9]+", "_", caption.lower()).strip("_")[:48]
        dst = FIGDIR / f"Figure_{i}_{slug}.jpg"
        im = Image.open(src)
        if im.mode in ("RGBA", "P", "LA"):
            bg = Image.new("RGB", im.size, "white")
            bg.paste(im, mask=im.convert("RGBA").split()[-1])
            im = bg
        im.save(dst, "JPEG", quality=95, dpi=(300, 300))
        made.append((dst.name, im.size, caption))
    return made


def main():
    if not SRC.exists():
        print("run build_manuscript.py first"); sys.exit(1)
    OUT.mkdir(exist_ok=True)
    text = SRC.read_text()

    for blind in (False, True):
        tag = "_blinded" if blind else ""
        staged = OUT / f".staged{tag}.md"
        staged.write_text(prepare(text, blind))
        label = "blinded" if blind else "with author block"
        print(f"\n{label}:")
        info = make_docx(staged, OUT / f"manuscript_maneto{tag}.docx")
        for k, v in info.items():
            print(f"  {k}: {v}")
        ok = make_pdf(staged, OUT / f"manuscript_maneto{tag}.pdf")
        print(f"  pdf: {'written' if ok else 'FAILED'}")
        staged.unlink()

    print("\nfigures (300 dpi JPEG, separate files):")
    for name, size, caption in export_figures():
        print(f"  {name}  {size[0]}x{size[1]}  - {caption}")

    print("\nfiles:")
    for f in sorted(OUT.rglob("*")):
        if f.is_file():
            print(f"  {f.relative_to(ROOT)}  {f.stat().st_size/1024:.0f} KB")


if __name__ == "__main__":
    main()
