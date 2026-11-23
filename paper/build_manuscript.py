"""
Assemble the submission manuscript from the section files.

The sections stay the single source of truth; this script orders them to the
Journal of Cheminformatics research-article structure and writes one document.
Edit the sections, not the output.

    ~/miniforge3/envs/clintox/bin/python3 paper/build_manuscript.py

Checks the journal's hard limits as it goes and fails loudly if one is broken.
"""

from pathlib import Path
import re
import sys

PAPER = Path(__file__).resolve().parent
OUT = PAPER / "manuscript_jcheminform.md"

# J Cheminformatics research-article order. Methods may follow the
# Introduction or sit at the end; placed at the end here, which is what the
# journal's own example structure does.
ORDER = [
    ("front_matter.md", None),
    ("01_introduction.md", "Introduction"),
    ("03_results.md", "Results"),
    ("04_discussion.md", "Discussion"),
    ("05_limitations.md", "Limitations"),
    ("02_methods.md", "Methods"),
]

ABSTRACT_MAX_WORDS = 350
CONTRIBUTION_MAX_SENTENCES = 3
KEYWORDS_RANGE = (3, 10)


def body_of(path: Path) -> str:
    """
    Return a section's manuscript content only.

    Drops the leading H1 and any block marked "> **Author note.**". Nothing
    else is removed: an earlier version stripped everything between the H1 and
    the first sub-heading, which silently deleted a real framing paragraph
    from the Results. Working notes must be marked to be dropped.
    """
    text = path.read_text()

    if path.name == "front_matter.md":
        text = text[text.index("## Title"):text.index("## Journal requirements")]

    out, in_note = [], False
    skipped_h1 = path.name == "front_matter.md"   # front matter has no H1
    for line in text.splitlines():
        if not skipped_h1 and line.startswith("# "):
            skipped_h1 = True
            continue
        if line.lstrip().startswith("> **Author note."):
            in_note = True
            continue
        if in_note:
            if line.lstrip().startswith(">"):
                continue
            in_note = False
        out.append(line)
    return "\n".join(out).strip()


def check_front_matter(text: str) -> list[str]:
    problems = []

    m = re.search(r"^## Abstract\s*\n(.*?)^### Scientific Contribution",
                  text, re.S | re.M)
    if not m:
        problems.append("abstract section not found")
    else:
        abstract = re.sub(r"(?m)^>.*$", "", m.group(1))
        abstract = re.sub(r"^\*.*?\*\s*$", "", abstract, flags=re.M)
        n = len(abstract.split())
        if n > ABSTRACT_MAX_WORDS:
            problems.append(f"abstract is {n} words, limit {ABSTRACT_MAX_WORDS}")
        else:
            print(f"  abstract: {n} words (limit {ABSTRACT_MAX_WORDS})")

    m = re.search(r"^### Scientific Contribution\s*\n(.*?)^## Keywords",
                  text, re.S | re.M)
    if not m:
        problems.append("Scientific Contribution section not found")
    else:
        body = re.sub(r"(?m)^>.*$", "", m.group(1))
        body = re.sub(r"^\*.*?\*\s*$", "", body, flags=re.M).strip()
        sentences = [s for s in re.split(r"(?<=[.!?])\s+", body) if s.strip()]
        if len(sentences) > CONTRIBUTION_MAX_SENTENCES:
            problems.append(f"Scientific Contribution has {len(sentences)} "
                            f"sentences, limit {CONTRIBUTION_MAX_SENTENCES}")
        else:
            print(f"  scientific contribution: {len(sentences)} sentences "
                  f"(limit {CONTRIBUTION_MAX_SENTENCES})")

    m = re.search(r"^## Keywords\s*\n(.*?)^---", text, re.S | re.M)
    if not m:
        problems.append("keywords section not found")
    else:
        kws = [k.strip() for k in m.group(1).replace("\n", " ").split(";")
               if k.strip()]
        lo, hi = KEYWORDS_RANGE
        if not lo <= len(kws) <= hi:
            problems.append(f"{len(kws)} keywords, journal wants {lo}-{hi}")
        else:
            print(f"  keywords: {len(kws)} (journal wants {lo}-{hi})")

    # every declaration the journal requires must be present as its own
    # bolded heading inside the Declarations section - not merely mentioned
    # somewhere in the file, which the requirements table would satisfy
    decl = re.search(r"^## Declarations\s*\n(.*?)^## ", text, re.S | re.M)
    if not decl:
        problems.append("Declarations section not found")
    else:
        block = decl.group(1)
        headings = {h.strip().rstrip('.').lower()
                    for h in re.findall(r"^\*\*(.+?)\*\*", block, re.M)}
        for required in ["Ethics approval and consent to participate",
                         "Competing interests", "Funding",
                         "Availability of data and materials",
                         "Authors' contributions"]:
            if required.rstrip('.').lower() not in headings:
                problems.append(f"declaration missing: {required}")
        print(f"  declarations: {len(headings)} present")

    return problems


def main():
    front = (PAPER / "front_matter.md").read_text()

    print("Checking front matter against journal limits:")
    problems = check_front_matter(front)
    if problems:
        print("\nFAILED:")
        for p in problems:
            print("  -", p)
        sys.exit(1)

    parts = [
        "<!-- Assembled by paper/build_manuscript.py. Do not edit this file;",
        "     edit the section files in paper/ and rebuild. -->",
        "",
    ]
    for filename, heading in ORDER:
        path = PAPER / filename
        if not path.exists():
            print(f"\nFAILED: missing section {filename}")
            sys.exit(1)
        if heading:
            parts.append(f"# {heading}\n")
        parts.append(body_of(path))
        parts.append("\n---\n")

    OUT.write_text("\n".join(parts).rstrip() + "\n")

    words = len(OUT.read_text().split())
    placeholders = len(re.findall(r"\[To complete|\[citation needed|"
                                  r"\[to be added|\[repository URL",
                                  OUT.read_text(), re.I))
    print(f"\nWrote {OUT.name}: {words:,} words, "
          f"{len(ORDER)} sections, {placeholders} placeholders outstanding")
    if placeholders:
        print("  (placeholders are intentional - the manuscript is not "
              "submission-ready until each is resolved)")


if __name__ == "__main__":
    main()
