"""
Reference data and renderers.

Bibliographic records come from `references/clintox_references.bib`, which was
fetched from the DOI registrar and the arXiv API rather than typed by hand.
A few entries that have no registrar record are defined here instead and are
marked `verified: False`.

In-text citations are written in the section files as `[cite:key1,key2]`.
`render()` turns those into numbered citations in a journal's style and
returns the matching reference list, numbered in order of first appearance.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
BIB = ROOT / "references" / "clintox_references.bib"

# Entries with no registrar record. Everything else is parsed from the bib.
MANUAL = {
    "rdkit": {
        "author": "Landrum, G., et al.",
        "year": None,
        "title": "RDKit: Open-source cheminformatics",
        "journal": None,
        "note": "Version 2026.3.6. https://www.rdkit.org",
        "verified": False,
    },
    "paszke2019": {
        "author": "Paszke, A., et al.",
        "year": "2019",
        "title": ("PyTorch: An Imperative Style, High-Performance Deep "
                  "Learning Library"),
        "journal": "Advances in Neural Information Processing Systems 32",
        "note": "arXiv:1912.01703",
        "verified": True,   # title, year, 21 authors confirmed via arXiv API
    },
    "oecd2007": {
        "author": "OECD",
        "year": "2007",
        "title": ("Guidance Document on the Validation of (Quantitative) "
                  "Structure-Activity Relationship [(Q)SAR] Models"),
        "journal": "OECD Series on Testing and Assessment, No. 69",
        "note": None,
        "verified": False,
    },
    "tripod2024": {
        "author": "Collins, G. S., et al.",
        "year": "2024",
        "title": ("TRIPOD+AI statement: updated guidance for reporting "
                  "clinical prediction models that use regression or machine "
                  "learning methods"),
        "journal": "BMJ",
        "volume": "385",
        "pages": "q902",
        "doi": "10.1136/bmj.q902",
        # The registrar record for this DOI carries no author list; the names
        # here are from recall and must be checked against the paper.
        "verified": False,
    },
}

# AJUR asks for Index Medicus style abbreviations. These are the common forms;
# confirm any you are unsure of before submitting.
ABBREV = {
    "Chemical Science": "Chem Sci",
    "Cell Chemical Biology": "Cell Chem Biol",
    "Journal of Chemical Information and Modeling": "J Chem Inf Model",
    "Journal of Medicinal Chemistry": "J Med Chem",
    "PLOS ONE": "PLoS One",
    "Nature Reviews Drug Discovery": "Nat Rev Drug Discov",
    "WIREs Computational Molecular Science": "WIREs Comput Mol Sci",
    "Cell": "Cell",
    "BMJ": "BMJ",
}


def _initials(name: str) -> str:
    """'Wu, Zhenqin' -> 'Wu, Z.'  ·  'Rogers, David' -> 'Rogers, D.'"""
    if "," in name:
        last, given = [p.strip() for p in name.split(",", 1)]
    else:
        parts = name.split()
        last, given = parts[-1], " ".join(parts[:-1])
    inits = " ".join(f"{g[0]}." for g in given.replace(".", " ").split() if g)
    return f"{last}, {inits}".strip().rstrip(",")


def _authors(raw: str) -> str:
    if not raw:
        return ""
    if raw.endswith("et al."):
        return raw
    people = [p.strip() for p in raw.split(" and ") if p.strip()]
    formatted = [_initials(p) for p in people]
    if len(formatted) == 1:
        return formatted[0]
    return ", ".join(formatted[:-1]) + ", and " + formatted[-1]


def load() -> dict:
    """Parse the bib, then layer the manual entries on top."""
    text = BIB.read_text()
    recs = {}
    for entry in re.split(r"\n\s*\n", text):
        entry = entry.strip()
        if not entry.startswith("@"):
            continue
        key = re.match(r"@\w+\{([^,]+),", entry).group(1)

        def field(name):
            m = (re.search(rf"{name}\s*=\s*\{{(.*?)\}}\s*,", entry, re.S)
                 or re.search(rf"{name}\s*=\s*\{{(.*?)\}}\s*\}}\s*$",
                              entry, re.S))
            if not m:
                return None
            v = " ".join(m.group(1).split())
            v = re.sub(r"<[^>]+>", "", v)          # publisher HTML in titles
            return " ".join(v.split())

        recs[key] = {
            "author": field("author"),
            "year": field("year"),
            "title": field("title"),
            "journal": field("journal") or field("booktitle"),
            "volume": field("volume"),
            "pages": field("pages"),
            "doi": field("DOI") or field("doi"),
            "note": (f"arXiv:{field('eprint')}" if field("eprint") else None),
            "verified": True,
        }
    recs.update(MANUAL)
    return recs


def format_ajur(rec: dict) -> str:
    """AJUR style: Authors (Year) Title, Journal Vol, Pages. DOI"""
    bits = []
    authors = _authors(rec.get("author") or "")
    if authors:
        bits.append(authors)
    if rec.get("year"):
        bits.append(f"({rec['year']})")
    line = " ".join(bits)

    title = (rec.get("title") or "").rstrip(".")
    line = f"{line} {title}" if line else title
    ends_punct = title.endswith(("?", "!"))

    journal = rec.get("journal")
    if journal:
        journal = ABBREV.get(journal, journal)
        tail = f", *{journal}*"
        if rec.get("volume"):
            tail += f" {rec['volume']}"
        if rec.get("pages"):
            tail += f", {rec['pages']}"
        line += tail
    if not (ends_punct and not journal):
        line = line.rstrip(".") + "."

    if rec.get("doi"):
        line += f" *https://doi.org/{rec['doi']}*"
    if rec.get("note"):
        line += f" {rec['note']}"
    return line


def render(markdown: str, style: str = "ajur"):
    """
    Replace [cite:a,b] with numbered citations and return (text, reference
    list, unknown keys). Numbers follow order of first appearance.
    """
    recs = load()
    order, unknown = [], []

    def number(key):
        if key not in recs and key not in unknown:
            unknown.append(key)
        if key not in order:
            order.append(key)
        return order.index(key) + 1

    def repl(m):
        keys = [k.strip() for k in m.group(1).split(",") if k.strip()]
        nums = [number(k) for k in keys]
        if style == "ajur":
            # bold superscript, en-dash for runs of three or more
            if len(nums) >= 3 and nums == list(range(nums[0], nums[-1] + 1)):
                body = f"{nums[0]}–{nums[-1]}"
            else:
                body = ", ".join(str(n) for n in nums)
            return f"^**{body}**^"
        return "[" + ", ".join(str(n) for n in nums) + "]"

    out = re.sub(r"\[cite:([^\]]+)\]", repl, markdown)

    lines = []
    for i, key in enumerate(order, start=1):
        rec = recs.get(key)
        if rec is None:
            lines.append(f"**{i}.** [MISSING REFERENCE: {key}]")
            continue
        flag = "" if rec.get("verified", True) else "  [metadata unverified]"
        lines.append(f"**{i}.** {format_ajur(rec)}{flag}")
    return out, "\n\n".join(lines), unknown
