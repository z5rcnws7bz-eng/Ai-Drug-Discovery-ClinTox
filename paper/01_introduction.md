# Introduction

> **Author note.** Citation placeholders follow the convention used in `02_methods.md` and
> `04_discussion.md`. They mark claims requiring a source before submission; the
> literature matrix in `references/` is not yet populated. No factual claim in
> this section should be taken as supported until its citation is supplied.

---

## 1.1 Toxicity and attrition in drug development

Unacceptable toxicity is among the principal reasons that candidate compounds
fail during clinical development, and failures that occur late are the most
costly, both in resources and in the opportunity cost of the programmes not
pursued [citation needed: clinical attrition and its causes]. Detecting
liabilities earlier — before substantial investment, and ideally before
synthesis — has therefore been a long-standing objective of computational
chemistry and, more recently, of machine learning applied to molecular
property prediction [citation needed: in silico toxicity prediction].

The appeal is straightforward. A model that can rank candidate molecules by
predicted liability could focus limited experimental capacity on the compounds
most likely to fail, or flag series that warrant closer scrutiny. The
corresponding risk is equally clear: a model trusted beyond its evidence could
deprioritise a safe compound, or provide false reassurance about an unsafe one.
Whether a given model is good enough for either use depends entirely on how
carefully its performance has been measured.

## 1.2 Molecular machine learning and the evaluation problem

Molecular property prediction is now a well-populated field, with established
benchmark suites, standard molecular representations and a broad range of model
architectures from linear baselines to graph neural networks and pretrained
molecular transformers [citation needed: MoleculeNet; molecular representation
learning]. Reported performance on public benchmarks has improved substantially
over time.

How much of that improvement reflects better models, and how much reflects the
conditions under which models are evaluated, is harder to establish. Benchmark
results are sensitive to decisions that are often reported briefly or not at
all: how the dataset was cleaned, how duplicates and stereochemistry were
handled, how the data were split, which metric was emphasised, and how many
times the model was trained before a number was reported. Each of these is a
degree of freedom, and in small datasets each can move reported performance by
an amount comparable to the differences between methods being compared.

## 1.3 Random splitting and scaffold generalization

The most consequential of these decisions is often the split. Under random
splitting, molecules are assigned to training and evaluation partitions without
regard to structure. Because chemical datasets are typically built from series
of related analogues, random splitting routinely places close structural
neighbours on both sides of the partition. A model can then perform well by
recognising chemistry it has already seen, which overstates how it would behave
on a genuinely novel compound [citation needed: analogue bias in molecular
benchmarks].

Scaffold-based splitting, commonly using Bemis-Murcko scaffolds, is the usual
response: molecules sharing a core scaffold are kept within a single partition,
so evaluation compounds come from structural families absent from training
[citation needed: Bemis-Murcko scaffolds; scaffold split practice]. This is
closer to the question drug discovery actually asks — how does the model behave
on a scaffold nobody has tested yet — and it is generally expected to yield
lower, more realistic performance estimates.

The expectation is widely held, but on any particular dataset the size of the
effect is an empirical question, and it may depend on which metric is used to
measure it. That dependence is the starting point for this study.

## 1.4 Class imbalance and the choice of metric

Clinical toxicity endpoints are typically imbalanced: most compounds in a
benchmark are not labelled toxic. Under imbalance, AUROC and AUPRC behave
differently. AUROC is computed across all decision thresholds and is heavily
influenced by the majority class, while AUPRC conditions on predicted positives
and is correspondingly more sensitive to performance on the rare class
[citation needed: AUROC versus AUPRC under class imbalance].

Where the quantity of interest is the rare class — which, for a toxicity
endpoint, it is — the two metrics can support different conclusions about the
same model. A study reporting only one of them may therefore reach a conclusion
that the other contradicts.

## 1.5 Benchmark quality

Benchmark datasets are assumed, often implicitly, to supply reliable labels.
Public molecular datasets are assembled from heterogeneous sources, and
structural duplication, inconsistent standardisation and contradictory
annotations are known to occur [citation needed: data quality in molecular
benchmarks]. Where a structure appears more than once with disagreeing labels,
identical feature vectors are placed in both classes, imposing an error floor
that no model can pass and that no amount of architectural work can address.

Such records are usually removed quietly, if they are detected at all, and the
effect of their removal is rarely quantified. Yet a curation step that changes
measured performance appreciably is a confounder of exactly the same kind as a
split choice or a metric choice.

## 1.6 Reproducibility of reported results

A final degree of freedom receives less attention than the others. A reported
benchmark number is usually produced by training a model once. For
deterministic methods this is unproblematic. For stochastic methods — and
particularly for neural networks trained on small datasets — a single run is a
draw from a distribution whose width may be substantial relative to the
differences under discussion [citation needed: variance in GNN molecular
property prediction].

Standard practice is to fix random seeds and report them. Whether seeding is
sufficient to make a result reproducible depends on the numerical environment,
and this is seldom verified.

## 1.7 Objective and research question

This study examines how the evaluation conditions above affect measured
performance for a single, clearly defined molecular toxicity task, under a
protocol fixed before any held-out data were examined.

**Primary research question.** How accurately can different model
architectures predict the ClinTox CT_TOX endpoint, and how much of their
apparent accuracy survives evaluation on previously unseen molecular scaffolds?

**Working hypothesis, tested rather than assumed.** Random molecular splitting
produces stronger apparent performance than scaffold-based evaluation, because
structurally related compounds can be distributed across training and
evaluation partitions.

The study addresses this through four comparisons, each pre-specified:

1. Repeated random against repeated scaffold-grouped validation, across
   logistic regression, random forest, XGBoost and a GINE graph neural network,
   with AUROC and AUPRC reported together.
2. A benchmark-faithful dataset against one from which contradictory
   structure-label pairs have been removed, to quantify the curation effect
   rather than absorb it.
3. Chirality-naive against chirality-aware molecular fingerprints, under both
   validation strategies.
4. A single locked held-out evaluation on partitions frozen before model
   development, reported with uncertainty estimates.

Chemical similarity, probability calibration and error analysis are used to
characterise where predictions are better or less supported.

**Post-hoc addition.** A fifth analysis, examining the reproducibility of the
locked graph-network result across repeated training runs and compute backends,
was **not pre-specified**. It was prompted by an anomaly observed in the locked
predictions after the test set was opened, and is reported as an unplanned
analysis in Results section 3.9 and Discussion section 4.6. Its findings
nonetheless affect which conclusions the pre-specified analyses can support,
and it is reported in full for that reason.

## 1.8 Scope

This is a retrospective, in silico, comparative benchmarking and validation
study. It introduces no new dataset, no new architecture and no new method. Its
contribution is a controlled comparison of evaluation designs on a single
endpoint, conducted under a fixed protocol with uncertainty and reproducibility
reported explicitly.

The endpoint is ClinTox CT_TOX, a binary clinical-trial toxicity label. Results
characterise performance on that endpoint. They do not constitute a prediction
of whether a compound is safe, they are not validated against any independent
dataset, and no compound was tested experimentally at any stage. Reporting is
informed by OECD principles for (Q)SAR model validation, TRIPOD+AI reporting
guidance and PROBAST+AI principles for model quality and risk of bias, used as
methodological guides rather than as claims of regulatory qualification; the
full mapping is given in `00_reporting_and_validation_framework.md`.
