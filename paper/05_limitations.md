# Limitations

> **Author note.** Organised against the PROBAST+AI domains used in
> `00_reporting_and_validation_framework.md`. These are limitations of the study
> as conducted, not caveats added for form.

---

## 5.1 Data source

**A single small public benchmark.** All results come from ClinTox: 1,484 raw
records, 1,442 after curation, 93 of them positive. No second dataset was used
at any stage, so nothing here distinguishes findings that are properties of
molecular toxicity prediction from properties of this particular benchmark.

**Demonstrably noisy labels.** Every repeated canonical structure carried
contradictory CT_TOX labels. That is a direct measurement of label
inconsistency within the dataset, and it places an unknown ceiling on
achievable performance. The rate among non-duplicated structures cannot be
estimated from these data.

**A curation decision that cuts both ways.** Removing contradictory duplicates
improved measured performance, but it also removed genuinely hard examples and
so made the task easier. Enrichment ratios are reported to separate this from
the change in prevalence, but they do not fully disentangle the two. Both
datasets are retained so the choice can be audited.

**Endpoint selection is not representative of drug discovery.** CT_TOX records
clinical trial toxicity outcomes for compounds that reached clinical trials.
Those compounds already passed earlier filters, so this chemical space is not
that of an early discovery campaign, and performance here should not be assumed
to transfer to screening-stage chemistry.

---

## 5.2 Predictors and representation

**Findings are conditional on one fingerprint family.** The classical results
rest on 2,048-bit Morgan fingerprints at radius 2. Radius, bit length, folding
and fingerprint type all affect performance, and only chirality encoding was
varied systematically. The conclusion that curation outweighs architecture is
established within this representation, not across representations generally.

**Narrow architecture scope.** Three classical models and one graph neural
network. No pretrained molecular model, no transformer-based representation, no
descriptor-based or ensemble approaches. The graph model was not tuned beyond
its pre-specified configuration.

**Multi-fragment handling.** All 14 multi-fragment records are
CT_TOX-positive, so any fragment policy interacts with the class balance.
Retaining them intact was a deliberate choice recorded in advance; stripping to
a largest fragment would have produced a different dataset, and that sensitivity
was not run.

---

## 5.3 Outcome

**The endpoint is a trial outcome, not a mechanism.** CT_TOX conflates many
toxicity mechanisms and trial-failure reasons under one binary label. No
mechanistic toxicological interpretation is offered, and the descriptor
differences between detected and missed compounds in Results section 3.8 are
reported as observations, not explanations.

**Endpoint noise is not separately quantified.** Beyond the duplicate-structure
analysis, there is no estimate of label error, and no analysis of whether
errors are random or systematic with respect to chemistry.

---

## 5.4 Analysis

**Ten positive molecules per locked partition.** This is the most serious
statistical limitation. Every locked interval is wide — the XGBoost random
AUPRC interval spans 0.257 to 0.790 — and no two locked numbers can be
confidently ranked. Point estimates should be read as indicative only.

**Repeated cross-validation folds are not independent.** Fold scores share
training data across repetitions. No significance testing was performed on
them and none should be; the development-stage comparisons are descriptive.

**The paired bootstrap is incomplete by construction.** It resamples the test
set and therefore captures sampling uncertainty but not training-run variance,
which for the graph model is the larger source. Even the widened intervals
reported in Results section 3.10 are optimistic.

**A single operating threshold.** Sensitivity and specificity are reported at
one threshold. No operating-point analysis at a pre-specified false-positive
rate was performed, which is what a deployment decision would require.

**Calibration assessed on the locked set only**, with 10 positives, so the
Brier skill scores are themselves imprecise.

---

## 5.5 Computational reproducibility

**One locked result did not replicate.** The originally reported locked GINE
performance was a single non-reproducible run; see Results section 3.9. It has
been superseded by a distribution over 21 seeds, and the original outputs are
retained as a provenance record.

**Deep-model results are backend-dependent.** The pipeline is bit-reproducible
on CPU but not on the GPU backend originally used. Anyone reproducing the graph
results must use CPU to obtain the reported values. This limitation applies to
the GNN only; the classical models are deterministic.

**The epoch-selection protocol is fragile.** Fixed training durations were
taken from median epochs selected by nested cross-validation, where per-fold
selections ranged from 10 to 91. A fixed-epoch protocol with no validation set
or early stopping was pre-specified and followed, but it is a weak design for a
model whose optimal stopping point is this unstable.

**Version control began after the analysis.** The repository opens with a
single snapshot commit, so there is no recorded history of the analysis as it
was originally developed.

---

## 5.6 Validation and applicability

**No external validation.** No independent toxicity dataset was evaluated.

**No prospective or experimental validation.** No compound was tested as a
result of a model prediction. No wet-lab work forms any part of this study.

**No formal applicability domain.** Chemical similarity and scaffold novelty
are used to characterise where predictions are better or less supported. This
is not a regulatory-qualified applicability domain and is not presented as one.

**Ligand-only.** ClinTox contains SMILES and labels. There are no protein
targets, structures or docking anywhere in this work, and no structure-based
claim is made. Any protein structure shown in presentation materials is
illustrative of proposed future work, not a result.

---

## 5.7 What this study does not claim

- That the models predict whether a drug is safe. They predict the ClinTox
  CT_TOX endpoint.
- That fingerprints outperform graph neural networks. That comparison is
  unresolved on these data.
- That scaffold splitting causes a large performance collapse. The AUPRC
  differences observed are consistent in direction but small in magnitude.
- That chemical dissimilarity has been shown to cause prediction failure. The
  evidence is correlational and based on small numbers of missed compounds.
- That any result here has been validated outside this benchmark.

---

## 5.8 What would most improve the study

In order of expected value:

1. External validation on an independent toxicity dataset — the single largest
   gap.
2. A larger or pooled positive class, to narrow intervals that are currently
   too wide to support ranking.
3. Operating-point analysis at a pre-specified false-positive rate.
4. Re-running the full architecture comparison with seed distributions
   throughout, so representation families can be compared on equal terms.
5. A fragment-policy sensitivity analysis, given that all multi-fragment
   records are positive.
