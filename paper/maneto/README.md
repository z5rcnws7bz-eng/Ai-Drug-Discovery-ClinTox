# Undergraduate-journal submission package

Built by `paper/convert_maneto.py` from `paper/manuscript_jcheminform.md`.
Rebuild after any change to a section file.

## Files

| File | Use |
|---|---|
| `manuscript_maneto_blinded.docx` | **Submit this.** No author name, for blind review |
| `manuscript_maneto_blinded.pdf` | Same, for your own reading |
| `manuscript_maneto.docx` | Author block included — your records, or a journal without blind review |
| `manuscript_maneto.pdf` | Same |
| `figures/Figure_N_*.jpg` | Five figures, 300 dpi JPEG, separate files as required |

61 pages double-spaced. Abstract is 299 words.

## Formatting applied

Read from Maneto's own submission page on 2026-11-23
(`tuljournals.temple.edu/index.php/maneto/submitresearch`) and verified in the
output:

- 12 pt Times New Roman
- 1 inch margins on all sides
- Double-spaced throughout
- Page numbers
- `.docx` format
- Abstract 299 words, inside the stated 100–300 range
- Figures exported separately as 300 dpi JPEGs, labelled Figure 1–5

These are also the ordinary conventions of most undergraduate research
journals, so this package travels if the destination changes.

---

## Read this before submitting to Maneto

**Maneto may no longer be active.** Two things found on its own site on
2026-11-23:

- The submission page still carries a notice dated 19 January 2021 saying it
  was not accepting submissions for Spring 2021 and would defer to the 2022
  volume.
- The archive lists three volumes: 2018, 2019 and 2020. There is no 2021 or
  later issue.

So the most recent published volume is five years old and the most recent
visible announcement is from 2021. The journal may have quietly stopped.
**Email `templemaneto@gmail.com` and confirm it is running before you spend
any more time on this target.**

If it is not, this package is still the right shape for other outlets. Options
worth checking: the Temple Undergraduate Research Symposium (which the poster
already targets), a departmental or college-level publication, or a
cross-institutional undergraduate research journal. The formatting here —
12 pt Times New Roman, 1 inch margins, double-spaced, separate figure files —
is close to universal for that category.

---

## Submission checklist

**Before you send anything**

- [ ] Confirm Maneto is accepting submissions
- [ ] Resolve the 19 placeholders (funding, competing interests, ORCID, author
      contributions, AI-use disclosure, repository link)
- [ ] Resolve the 13 `[citation needed]` markers and build the reference list
      from `references/clintox_references.ris`
- [ ] Decide the author list — faculty mentor included or not
- [ ] Choose a Creative Commons licence (Maneto suggests CC BY-NC-SA but leaves
      it to the author)
- [ ] Decide whether the code repository is public, since the manuscript's data
      availability statement points at it

**Eligibility, from Maneto's page**

- [ ] Research conducted within a Temple undergraduate program
- [ ] You are a current undergraduate, or within a year of graduation
- [ ] IRB approval — not applicable here; this study used a public dataset and
      no live subjects

**The email itself**

- Send to `submissions.maneto@gmail.com`
- Subject: `Research - Jace E. Roman, Does molecular machine learning
  generalize to new chemistry?`
- Include: full name, co-authors if any, full title, academic department, and
  everyone involved with the role they played
- Attach: the blinded `.docx` and the five figure JPEGs
- State your Creative Commons choice
- If the attachments are too large, send the figures via Google Drive

**One point of judgement.** Maneto asks for field-appropriate style and points
at the Purdue OWL. This manuscript follows the conventions of the
cheminformatics literature rather than APA or MLA, which is the right choice
for the field — but be ready to explain that if an editor asks, and to convert
the reference list if they insist.
