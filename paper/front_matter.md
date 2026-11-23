# Front matter — Journal of Cheminformatics format

Formatted to the *Journal of Cheminformatics* research-article requirements.
Assembled into a single manuscript by `paper/build_manuscript.py`.

**Verify before submitting.** The requirements this follows were read from a
third-party template summary (SciSpace, page authored 17 August 2026), not from
the journal. Check each against the journal's own guide for authors at
`https://jcheminf.biomedcentral.com` before you rely on it.

---

## Title

Does molecular machine learning generalize to new chemistry? A locked-protocol
benchmark of clinical toxicity prediction on ClinTox

## Authors

Jace E. Roman<sup>1</sup>

<sup>1</sup> Temple University, Philadelphia, Pennsylvania, USA

Corresponding author: Jace E. Roman — jace.roman@temple.edu

ORCID: [to be added]

> **Authorship is not settled.** The collaborator brief describes this as
> faculty-mentored work, but no mentor is named anywhere in the project. Decide
> the author list, order and contributions before submission, not after.

---

## Abstract

*Unstructured, 350 words maximum, no references, minimal abbreviations.*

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

*Maximum three sentences, per the journal's requirement.*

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

*Every one of these is required by the journal. None is complete.*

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

## Journal requirements this follows

| Element | Requirement |
|---|---|
| Abstract | Unstructured, max 350 words, no references, minimal abbreviations |
| Scientific Contribution | Required section, max 3 sentences |
| Keywords | 3 to 10 |
| Structure | Introduction, Results, Discussion (may be combined with Results), Conclusions, Methods (may follow Introduction) |
| References | Springer Basic style, numbered in order of appearance, DOIs where available |
| Declarations | Ethics, competing interests, funding, data availability |
| Peer review | Single-anonymous |
| Submission portal | submission.nature.com/new-submission/13321/3 |

Graphical abstract is optional (920 x 300 px, max 150 KB). There is no stated
overall word limit for research articles.
