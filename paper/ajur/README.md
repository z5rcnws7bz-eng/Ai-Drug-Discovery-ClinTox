# AJUR submission package

Built by `paper/build_ajur.py`. Style read from
`ajuronline.org/uploads/AJUR_style.pdf` on 2026-11-23.

| File | |
|---|---|
| `manuscript_ajur.docx` | Editable file — AJUR requires one |
| `manuscript_ajur.pdf` | AJUR requires a PDF alongside it |

25 pages.

## Applied and verified

- Garamond throughout; 16 pt bold title in Title Capitalization, 10 pt body,
  8 pt inside tables
- Margins 1 inch top and bottom, 0.75 inch left and right
- Single-spaced, left-aligned, no indents, **no page numbering**
- Section headings bold ALL CAPS and unnumbered; subsections mixed case italic
- AJUR's obligatory STEM section order, in full:
  ABSTRACT, KEYWORDS, INTRODUCTION, METHODS AND PROCEDURES, RESULTS,
  DISCUSSION, CONCLUSIONS, ACKNOWLEDGMENTS, REFERENCES, ABOUT STUDENT AUTHOR,
  PRESS SUMMARY
- Nine keywords, capitalized, semicolon-separated, no final period
- No first person anywhere — AJUR forbids "I" and "we"
- Communicating author marked with an asterisk; affiliation by superscript
  letter

Three sections AJUR requires that the journal draft did not have were written
for this version: **CONCLUSIONS**, **ABOUT STUDENT AUTHOR** and **PRESS
SUMMARY**. The press summary is a plain-language rewrite of the abstract, as
AJUR asks. Limitations became a subsection of DISCUSSION, since AJUR's outline
has no separate Limitations section.

## Still needed — the build prints these each run

1. **Mentor email and approval form.** AJUR will not open the submission until
   your mentor files a separate form from an institutional email confirming
   they edited the manuscript.
2. **Seven nominated reviewers** — name, institution, email — who are not your
   or your mentor's collaborators, colleagues, teachers or mentees.
3. **References.** The body still carries thirteen `[citation needed]` markers,
   so no numbered list exists yet. AJUR wants bold superscript numbers after
   punctuation, and a specific list format. Verified records for twenty-two
   sources are in `references/`.
4. **Five `[TO COMPLETE]` markers**: department, mentor email,
   acknowledgments, references, student bio.
5. **Numbers under ten written as digits** — roughly 49 remain in the body.
   AJUR spells these out outside of data and statistics. The abstract,
   conclusions and press summary already comply.
6. **Figures are not embedded.** AJUR wants them placed in the text, not
   wrapped, with titles below in Garamond 8 beginning "**Figure 1.**". The
   files are in `paper/maneto/figures/` at 300 dpi.

## A note on the PDF

The PDF uses **EB Garamond**, the LaTeX package, because no Garamond is
installed on this machine. The `.docx` names Garamond itself and will render
correctly wherever that font is present. The two are near-identical in
appearance but not byte-identical in metrics. If AJUR objects, open the `.docx`
in Word on a machine with Garamond and export the PDF from there.
