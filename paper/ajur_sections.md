# AJUR-specific sections

Sections the AJUR style requires that the Journal of Cheminformatics draft does
not have, plus an abstract rewritten to AJUR's rules. Assembled by
`paper/build_ajur.py`.

AJUR style read from `ajuronline.org/uploads/AJUR_style.pdf` on 2026-11-23.
Rules applied here: no first person, numbers under ten spelled out, no
references in the abstract, eight to ten capitalized keywords separated by
semicolons with no final period.

---

## TITLE

Does Molecular Machine Learning Generalize to New Chemistry? A Locked-Protocol
Benchmark of Clinical Toxicity Prediction on ClinTox

## AUTHORS

Jace E. Roman\*^a^

^a^Department of [TO COMPLETE], Temple University, Philadelphia, PA

Students: jace.roman@temple.edu\*

Mentor: [TO COMPLETE — AJUR requires a mentor email, and will not open the
submission until the mentor files a separate approval form]

## ABSTRACT

Early prediction of clinical toxicity is central to drug development, and
molecular machine-learning models are routinely benchmarked against it. Most
benchmarks report performance on randomly split data, which can distribute
structurally related compounds across training and evaluation sets. This study
measured how much of that apparent performance survives chemically stricter
evaluation, under a protocol fixed before any held-out data were examined.

An audit of the ClinTox benchmark, CT_TOX endpoint, identified nineteen
duplicated canonical structures, all carrying contradictory toxicity labels.
Removing the thirty-eight affected records gave a structure-consistent set of
1,442 molecules, ninety-three of them positive, a prevalence of 6.45%.
Logistic regression, random forest, XGBoost using 2,048-bit chirality-aware
Morgan fingerprints at radius two, and a GINE graph neural network were
compared under repeated stratified random and repeated Bemis-Murcko
scaffold-grouped cross-validation, five folds by ten seeds. Held-out partitions
were frozen before model development and evaluated once.

Curation raised mean AUPRC by 0.081 under random and 0.035 under scaffold
validation, exceeding any difference between model families. Chirality-aware
fingerprints helped twice as much under scaffold validation, 0.036, as under
random validation, 0.018. AUROC differed by at most 0.007 between strategies
while AUPRC fell consistently, indicating that the choice of metric rather than
of model determined whether a generalization gap was visible. On the locked
partitions, 145 and 144 molecules with ten positives each, XGBoost reached
AUPRC 0.523 and 0.392, 7.6 and 5.6 times the base rate.

The locked graph-network result did not replicate. Rerunning the identical
protocol across twenty-one seeds on a deterministic backend gave AUPRC 0.365,
standard deviation 0.135, and 0.267, standard deviation 0.110, against reported
values of 0.064 and 0.150. With the seed held fixed, ten repeats on a
non-deterministic backend spanned 0.070 to 0.592.

Limitations are substantial: one small retrospective benchmark with
demonstrably noisy labels, ten positive molecules per locked partition,
sensitivity of 0.40 to 0.50 at the operating threshold, and no external or
prospective validation. These results characterize the ClinTox CT_TOX endpoint,
not clinical drug safety.

## KEYWORDS

Molecular Machine Learning; Toxicity Prediction; Scaffold Splitting; Model
Generalization; Reproducibility; Benchmark Data Quality; Class Imbalance;
ClinTox; Cheminformatics

## CONCLUSIONS

On this benchmark, the way performance was measured and the way the dataset was
curated affected the reported result more than the choice of model family did.
Removing thirty-eight contradictory structure-label records changed mean AUPRC
by more than the spread between the weakest and strongest classical
architecture tested. Encoding stereochemistry helped roughly twice as much
under scaffold-separated evaluation as under random evaluation, consistent with
finer structural detail mattering most where close training analogues are
absent.

The choice of metric determined whether a generalization gap was observable at
all. AUROC moved by at most 0.007 between random and scaffold-separated
validation, once in favor of the harder design, while AUPRC fell under every
architecture. On an endpoint with a prevalence of 6.45%, reporting AUROC alone
would have concealed the effect.

Under a protocol fixed before any held-out data were examined, a chirality-aware
fingerprint gradient-boosting model retained enrichment of 7.6 and 5.6 times the
base rate on untouched molecules, while missing half of the toxic compounds at
the operating threshold. That supports use as a triage aid and rules out any use
in which a negative prediction is read as evidence of safety.

The locked graph-network result did not replicate, and the cause was
non-determinism in the compute backend rather than anything about the model or
the data. Seeding did not pin the result, a pre-registered protocol did not
prevent the error, and the failure was invisible in the summary statistics. A
single-run deep-model result on a dataset of this size should not be
interpreted without replication, and the comparison between fingerprint and
graph representations remains open on these data.

Future work should prioritize external validation on an independent toxicity
dataset, a larger positive class, operating-point analysis at a pre-specified
false-positive rate, and architecture comparisons reported as seed
distributions throughout.

## ACKNOWLEDGMENTS

[TO COMPLETE. AJUR asks for "The author thanks…", not "would like to thank",
and co-authors must not be listed here. Name the faculty mentor and anyone who
advised, and state if the work was unfunded.]

## REFERENCES

[TO COMPLETE. The manuscript body still carries thirteen `[citation needed]`
markers rather than numbered citations, so no numbered reference list can be
generated yet. Verified records for twenty-two candidate sources are in
`references/clintox_references.ris`, and `references/literature_matrix.md` maps
each marker to its candidates.

AJUR's format, from its style guide: bold superscript numbers in the text,
placed after punctuation with no space, separated by comma and space, or by an
en-dash for runs of more than two. In the list, numbers are bold with a period
and hang left, the year follows the authors in parentheses, journal titles are
italicized and abbreviated, DOIs are given and italicized, page ranges are
inclusive and use an en-dash.]

## ABOUT STUDENT AUTHOR

[TO COMPLETE. AJUR requires this section. One or two sentences: expected
graduation date, major, and what comes next. For example, "Jace E. Roman will
graduate in [month year] with a degree in [major]."]

## PRESS SUMMARY

Computer models that predict whether a drug candidate will prove toxic are
usually tested by splitting a chemical dataset at random. That is an easy test:
closely related molecules end up on both sides of the split, so a model can
score well by recognizing chemistry it has already seen. This study retested
such models on a harder and more realistic split, in which whole families of
related molecules were held back entirely, and fixed the testing procedure in
advance so the results could not be tuned after the fact.

Two findings stand out. First, the quality of the benchmark mattered more than
the choice of model: every molecule that appeared twice in the dataset had been
labeled both toxic and non-toxic, and cleaning those contradictions changed
measured accuracy more than switching between model families did. Second, one
of the study's own headline results turned out not to be repeatable. Rerunning
an identical analysis produced a very different number, and the cause was
traced to the computer hardware the model was trained on rather than to the
science. Setting a random seed, the standard safeguard, did not prevent it.

The practical message is that a single reported number from a deep-learning
model trained on a small dataset should not be trusted until someone has run it
again.
