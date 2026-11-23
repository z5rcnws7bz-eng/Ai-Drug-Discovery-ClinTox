# Front matter — Journal of Cheminformatics format

Formatted to the *Journal of Cheminformatics* research-article requirements.
Assembled into a single manuscript by `paper/build_manuscript.py`.

**Verification status, checked 2026-11-23** against the journal's own
submission guidelines at `https://link.springer.com/journal/13321/submission-guidelines`.
The journal has migrated from BioMed Central to Springer Nature Link; the old
`jcheminf.biomedcentral.com` guideline URLs now redirect to the journal home.

Some requirements are confirmed and some are not — the table at the end of this
file says which. **Two items the abstract above depends on could not be
confirmed from the journal's own site** (see "Not verified" below).

---

## Title

Does molecular machine learning generalize to new chemistry? A locked-protocol
benchmark of clinical toxicity prediction on ClinTox

## Authors

Jace E. Roman<sup>1</sup>

<sup>1</sup> Temple University, Philadelphia, Pennsylvania, USA

Corresponding author: Jace E. Roman — jace.roman@temple.edu

ORCID: [to be added]

> **Author note.** Authorship is not settled. The collaborator brief
> describes this as faculty-mentored work, but no mentor is named anywhere in
> the project. Decide the author list, order and contributions before
> submission, not after.

---

## Abstract

> **Author note.** Unstructured, 350 words maximum, no references, minimal
> abbreviations.

Early prediction of clinical toxicity is central to drug development, and
molecular machine-learning models are routinely benchmarked against it. Most
benchmarks report performance on randomly split data, which can distribute
structurally related compounds across training and evaluation sets. We asked
how much measured performance survives chemically stricter evaluation under a
protocol fixed before held-out data were examined.

Auditing the ClinTox benchmark (CT_TOX endpoint), we found 19 duplicated
canonical structures, all carrying contradictory toxicity labels. Removing the
38 affected records gave a structure-consistent set of 1,442 molecules
(93 positive, 6.45%). We compared logistic regression, random forest, XGBoost
(2,048-bit Morgan fingerprints, radius 2, chirality-aware) and a GINE graph
neural network under repeated stratified random and repeated Bemis-Murcko
scaffold-grouped cross-validation (5 folds, 10 seeds). Held-out partitions were
frozen before model development and evaluated once.

Curation raised mean AUPRC by 0.081 under random and 0.035 under scaffold
validation, exceeding any difference between model families. Chirality-aware
fingerprints helped twice as much under scaffold (+0.036) as random validation
(+0.018). AUROC differed by at most 0.007 between strategies while AUPRC fell
consistently: the choice of metric, not of model, determined whether a
generalization gap was visible. On the locked partitions (145 and 144
molecules, 10 positives each), XGBoost reached AUPRC 0.523 and 0.392, 7.6 and
5.6 times the base rate.

The locked graph-network result did not replicate: rerunning the identical
protocol across 21 seeds on a deterministic backend gave AUPRC 0.365 (SD 0.135)
and 0.267 (SD 0.110), against reported values of 0.064 and 0.150. With the seed
held fixed, ten repeats on a non-deterministic backend spanned 0.070 to 0.592.

Limitations are substantial: one small retrospective benchmark with noisy
labels, ten positives per locked partition, sensitivity of 0.40 to 0.50, and no
external or prospective validation. These results characterise the ClinTox
CT_TOX endpoint, not clinical drug safety.

### Scientific Contribution

> **Author note.** Maximum three sentences, per the journal's requirement.

This work quantifies how dataset curation, metric choice and evaluation design
affect measured performance on a widely used molecular toxicity benchmark,
under a protocol fixed before any held-out data were examined. It shows that
curating contradictory structure-label pairs changes AUPRC more than
substituting one model family for another, and that AUROC and AUPRC disagree
about whether scaffold-separated evaluation degrades performance at all. It
further documents a locked held-out result that failed to replicate because of
compute-backend non-determinism, establishing that reporting a random seed is
not by itself evidence that a deep-model result is reproducible.

## Keywords

molecular machine learning; toxicity prediction; scaffold splitting; model
generalization; reproducibility; benchmark data quality; class imbalance;
ClinTox

---

## Declarations

> **Author note.** Every one of these is required by the journal. None is
> complete.

**Ethics approval and consent to participate.** Not applicable. This study used
a publicly available molecular dataset and involved no human participants,
human data or animals.

**Consent for publication.** Not applicable.

**Competing interests.** [To complete. State "The author declares no competing
interests" if true.]

**Funding.** [To complete. State explicitly if the work received no funding.]

**Availability of data and materials.** The ClinTox dataset is publicly
available as part of the MoleculeNet benchmark suite. All analysis code, result
tables, figures and split assignments generated in this study are available at
[repository URL — **the repository is currently local only and has no remote;
decide whether to publish it before claiming availability**].

**Authors' contributions.** [To complete, after the author list is settled.]

**Acknowledgements.** [To complete.]

**Use of AI tools.** [To complete, and do not skip this. Parts of this work
were produced with AI assistance: an AI assistant performed the multi-seed
reproducibility analysis, drafted manuscript sections from the result tables,
and built the figures and poster. Check the journal's current policy on
declaring AI assistance and disclose accordingly. Journal policies generally
prohibit listing an AI tool as an author while requiring its use to be
described.]

---

## Journal requirements

### Confirmed from the journal's submission guidelines (2026-11-23)

| Element | Requirement |
|---|---|
| Access model | Fully open access. **APC £1,690 / $2,390 / €1,990**, plus VAT or local tax, set at the date of acceptance |
| APC relief | Springer Nature institutional agreements, discounts and waivers exist — **check whether Temple has an agreement before submitting** |
| Scope | "all aspects of cheminformatics… QSAR, and data mining techniques" — this study fits |
| Line spacing | Double |
| Numbering | Line and page numbering required |
| Units | SI |
| Page breaks | Do not use |
| File formats | DOC, DOCX, RTF, or TeX/LaTeX. Editable source required; PDF alone is rejected |
| LaTeX | Springer Nature LaTeX template encouraged; compiled with pdfLaTeX, TeXLive 2021 |
| Data availability | Required section. Datasets must be referenced with an accession number or DOI. For software: project name, home page, archived version DOI, licence |
| Citable sources | Only published or in-press articles, and public preprints. No unpublished data or personal communications in the reference list |
| Journal abbreviations | Index Medicus / MEDLINE |
| Footnotes | Permitted; no other note style |
| Submission portal | `submission.nature.com/new-submission/13321/3` |

### Not verified — confirm before submitting

The journal's **article-type page**, which carries the per-article-type rules,
is not reachable from the migrated submission-guidelines page, and the legacy
BioMed Central URL for it redirects to the journal home. The following four
items therefore come from a third-party summary (SciSpace, page authored
17 August 2026) and **have not been confirmed against the journal**:

| Element | Unconfirmed claim | Why it matters |
|---|---|---|
| Abstract | Unstructured, max 350 words | The abstract above is 299 words, so it passes if the limit is 350 — but the limit is unconfirmed |
| Scientific Contribution | Required section, max 3 sentences | If this is not a current requirement, the section should be removed; if it is, it is mandatory |
| Keywords | 3 to 10 | Eight are supplied |
| References | Springer Basic style, numbered in order of appearance | Affects every citation |

Quickest ways to settle these: open two or three recent research articles in
the journal and read their front matter, or ask the editorial office. The
"Scientific Contribution" section is distinctive enough that a glance at any
recent paper will confirm or refute it immediately.

### Also unconfirmed

Graphical abstract specification (SciSpace: optional, 920 x 300 px, max 150 KB)
and the absence of an overall word limit for research articles.
