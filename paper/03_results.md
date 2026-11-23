# Results

## 3.0 How these results are reported

Development-stage results are reported separately from locked held-out results
throughout, and are not presented as estimates of the same quantity.
Development results describe performance under repeated resampling of the
development partition; locked results describe a single evaluation on data
untouched during model development.

---

## 3.1 Dataset characteristics

Of the 1,484 ClinTox records, 1,480 yielded valid molecules under RDKit; 4 were
invalid and excluded. The 1,480 valid records corresponded to 1,461 unique
canonical structures. Nineteen canonical structures appeared more than once,
accounting for 38 records, and **all 19 duplicate groups carried contradictory
CT_TOX labels** — that is, every structure represented more than once in
ClinTox was labelled both toxic and non-toxic.

Two frozen analysis datasets were constructed:

| Dataset | Records | Negative | Positive | Prevalence |
|---|---|---|---|---|
| Benchmark-faithful | 1,480 | 1,368 | 112 | 7.57% |
| Structure-consistent (primary) | 1,442 | 1,349 | 93 | 6.45% |

The benchmark-faithful set retains the contradictory duplicates for
comparability with published ClinTox results. The structure-consistent set
removes all 38 affected records and is the primary analysis dataset.

Chemical diversity is high relative to dataset size. The 1,480 valid molecules
span 783 unique non-empty Bemis-Murcko scaffolds, of which 600 (76.6%) occur
exactly once; a further 129 molecules are acyclic and have an empty Murcko
scaffold. Most of this benchmark is therefore chemistry the model encounters a
single time.

Fourteen records (0.95%) are multi-fragment. All fourteen are CT_TOX-positive
and FDA_APPROVED-negative, and include metal-containing and otherwise
chemically meaningful multi-component structures. They were retained rather
than reduced to a largest fragment, since stripping them would have
preferentially altered the positive class.

Acyclic molecules were assigned unique group identifiers rather than pooled
into a single artificial scaffold family. Scaffold-overlap quality control
confirmed zero intersection between training, validation and test partitions.

---

## 3.2 Development-stage model performance

Three classical architectures were evaluated under repeated stratified random
cross-validation and repeated Bemis-Murcko scaffold-grouped cross-validation
(5 folds, 10 seeds; 50 evaluations per model per strategy), on the
structure-consistent dataset with chirality-naive fingerprints.

| Model | Random AUROC | Scaffold AUROC | Random AUPRC | Scaffold AUPRC |
|---|---|---|---|---|
| Logistic regression | 0.825 (SD 0.045) | 0.818 (SD 0.049) | 0.441 (SD 0.090) | 0.401 (SD 0.086) |
| Random forest | 0.827 (SD 0.049) | 0.829 (SD 0.053) | 0.400 (SD 0.089) | 0.385 (SD 0.096) |
| XGBoost | 0.862 (SD 0.041) | 0.858 (SD 0.047) | 0.462 (SD 0.083) | 0.433 (SD 0.113) |

XGBoost achieved the highest mean AUROC and AUPRC under both strategies.

The difference between validation strategies depends almost entirely on which
metric is reported. AUROC changed by at most 0.007 across all three
architectures, and for random forest the scaffold-separated estimate was
marginally *higher* (-0.003). AUPRC fell under scaffold validation for every
architecture, by 0.040 (logistic regression), 0.015 (random forest) and 0.029
(XGBoost).

Given a positive prevalence of 6.45%, AUPRC is the more informative of the two
metrics here. Reporting AUROC alone would have indicated no meaningful
difference between random and scaffold-separated evaluation.

Fold scores within a repeated cross-validation design are not independent
observations, and no significance testing was performed on them. These values
are descriptive.

---

## 3.3 Chemical similarity between partitions

To test whether the AUPRC difference is attributable to chemical familiarity,
the maximum Tanimoto similarity of each validation molecule to its training
partition was computed.

| Validation | Mean max. similarity | Median | SD | Range |
|---|---|---|---|---|
| Random | 0.504 | 0.477 | 0.207 | 0.167 – 1.000 |
| Scaffold | 0.447 | 0.453 | 0.168 | 0.157 – 0.879 |

Random validation exposes models to chemically more familiar molecules, and
includes cases of near-identity with a training compound (maximum similarity
1.000), which scaffold-grouped splitting excludes (maximum 0.879). The
difference in means is modest, and the distributions overlap substantially.
This is consistent with the hypothesis that random splitting inflates apparent
performance through chemical familiarity, but the similarity analysis alone
does not establish it as the cause.

---

## 3.4 Sensitivity to dataset construction

Identical XGBoost protocols were run on both frozen datasets.

| Dataset | Validation | AUPRC | Prevalence | AUPRC / prevalence |
|---|---|---|---|---|
| Benchmark-faithful | Random | 0.381 (SD 0.081) | 7.57% | 5.04 |
| Structure-consistent | Random | 0.462 (SD 0.083) | 6.45% | 7.17 |
| Benchmark-faithful | Scaffold | 0.398 (SD 0.087) | 7.57% | 5.26 |
| Structure-consistent | Scaffold | 0.433 (SD 0.113) | 6.45% | 6.72 |

Removing the 38 contradictory records raised mean AUPRC by 0.081 under random
and 0.035 under scaffold validation. Because removal also lowers prevalence,
the enrichment ratio is the fairer comparison; it rises from 5.04 to 7.17 and
from 5.26 to 6.72 respectively, so the gain is not an artefact of the changed
base rate.

**This curation effect is larger than the difference between any two model
families tested** (compare the 0.062 AUPRC spread between random forest and
XGBoost under random validation). Within this study, data quality was the
single largest controllable influence on measured performance.

---

## 3.5 Stereochemical encoding

Chirality-aware Morgan fingerprints (radius 2, 2,048 bits) were compared
against chirality-naive fingerprints under the same XGBoost protocol.

| Validation | Representation | AUROC | AUPRC |
|---|---|---|---|
| Random | Achiral | 0.862 (SD 0.041) | 0.462 (SD 0.083) |
| Random | Chiral | 0.864 (SD 0.040) | 0.481 (SD 0.080) |
| Scaffold | Achiral | 0.858 (SD 0.047) | 0.433 (SD 0.113) |
| Scaffold | Chiral | 0.866 (SD 0.041) | 0.470 (SD 0.095) |

Encoding stereochemistry improved AUPRC by 0.018 under random validation and
0.036 under scaffold validation — approximately twice the benefit under the
chemically stricter design. Stereochemical information appears to contribute
most where the model has least closely related training chemistry to rely on.
The chirality-aware representation was selected for the locked evaluation on
this basis, before any held-out data were examined.

---

## 3.6 Graph neural network, development stage

A GINE graph neural network (3 message-passing layers, hidden dimension 64,
dropout 0.30, AdamW) was evaluated by nested cross-validation, with the
training epoch selected on an inner validation split within each outer fold.

| Validation | AUROC | AUPRC | Per-fold AUPRC range | Selected epochs |
|---|---|---|---|---|
| Random | 0.877 (SD 0.039) | 0.446 (SD 0.190) | 0.179 – 0.646 | 29, 36, 37, 47, 91 |
| Scaffold | 0.843 (SD 0.036) | 0.358 (SD 0.097) | 0.241 – 0.495 | 10, 20, 26, 38, 55 |

At the development stage the graph model was broadly comparable to
fingerprint XGBoost (random AUPRC 0.446 against 0.462; scaffold 0.358 against
0.433), and it showed the same directional pattern: AUPRC lower under scaffold
validation.

Two features of this table matter for interpretation. The across-fold standard
deviation of AUPRC under random validation (0.190) is approximately 40% of the
mean, far larger than for any classical model. And the epoch selected by inner
validation varied between 29 and 91 under random validation and between 10 and
55 under scaffold validation, indicating that the optimal stopping point is
itself unstable. The median selected epoch per strategy (37 random, 26
scaffold) was pre-specified as the fixed training duration for the locked
evaluation.

---

## 3.7 Locked held-out performance

Held-out partitions were frozen before model development, were not used for
model selection, representation choice or hyperparameter tuning, and were
evaluated once. Each contains 10 CT_TOX-positive molecules.

| Model | Partition | N | AUROC | AUPRC | Interval | AUPRC / prevalence |
|---|---|---|---|---|---|---|
| XGBoost | Random | 145 | 0.794 | 0.523 | 0.257 – 0.790 | 7.58 |
| XGBoost | Scaffold | 144 | 0.904 | 0.392 | 0.240 – 0.720 | 5.64 |
| GINE | Random | 145 | 0.843 | 0.365 | 0.140 – 0.632 | 5.29 |
| GINE | Scaffold | 144 | 0.812 | 0.267 | 0.097 – 0.479 | 3.85 |

The interval basis differs by model and the two are not interchangeable. For
XGBoost it is a stratified bootstrap over the test set (2,000 resamples). For
GINE it is the observed range across 21 training seeds, for reasons set out in
section 3.9; a test-set bootstrap would substantially understate uncertainty
for that model.

Chirality-aware fingerprint XGBoost retained enrichment of 7.58 and 5.64 times
the base rate on data it had never seen. Both models retained predictive signal
above prevalence under both partitioning strategies.

Development and locked estimates did not move in a consistent direction.
XGBoost AUPRC rose from 0.481 to 0.523 on the random partition and fell from
0.470 to 0.392 on the scaffold partition; GINE fell on both (0.446 to 0.365;
0.358 to 0.267). With 10 positives per partition, these shifts are within the
range attributable to sampling.

---

## 3.8 Calibration and error analysis

Calibration was assessed for the locked XGBoost predictions against a
base-rate forecaster.

| Partition | Brier | Baseline Brier | Brier skill | Log loss |
|---|---|---|---|---|
| Random | 0.0545 | 0.0642 | 0.151 | 0.184 |
| Scaffold | 0.0578 | 0.0646 | 0.106 | 0.201 |

Brier skill scores are positive but modest, and lower under scaffold
separation. The predicted probabilities carry real information but should be
read as a triage ranking rather than as calibrated risks.

At the operating threshold used for error analysis:

| Partition | TP | FN | Sensitivity | Specificity | Mean sim. detected | Mean sim. missed |
|---|---|---|---|---|---|---|
| Random | 4 | 6 | 0.40 | 0.956 | 0.514 | 0.415 |
| Scaffold | 5 | 5 | 0.50 | 0.955 | 0.445 | 0.378 |

High specificity coexists with weak recall: the model misses half of the toxic
compounds in both partitions. Missed positives were consistently less similar
to the training set than detected positives, by 0.099 (random) and 0.067
(scaffold) mean maximum Tanimoto. The direction is consistent across both
partitions and matches the similarity analysis in section 3.3, but with five or
six missed compounds per partition these comparisons are descriptive only.

Missed positives also differed in bulk descriptors — under random evaluation,
mean molecular weight 343 for missed against 529 for detected; under scaffold
evaluation, 525 against 664 — but with these sample sizes no mechanistic
interpretation is offered.

---

## 3.9 Reproducibility of the locked graph-network result

The locked GINE evaluation as originally executed produced random-partition
AUROC 0.449 and AUPRC 0.064 — below prevalence — and scaffold-partition AUROC
0.766 and AUPRC 0.150. Inspection of the saved predictions showed the
random-partition model had assigned probability 0.000 to all ten positive
molecules, despite a positive class weight of approximately 14.5 in the loss.

Rerunning the identical protocol — same frozen partitions, same architecture,
same hyperparameters, same fixed epoch counts — and varying only the random
seed gave, over 21 runs:

| Partition | Originally reported | Rerun mean (SD) | Range | Runs at or below reported |
|---|---|---|---|---|
| Random | 0.064 | 0.365 (0.135) | 0.140 – 0.632 | 0 of 21 |
| Scaffold | 0.150 | 0.267 (0.110) | 0.097 – 0.479 | 4 of 21 |

No rerun collapsed, and the originally reported random-partition value lies
below every one of the 21 reproducible runs.

The source of the discrepancy is the compute backend rather than the seed. On
CPU the pipeline is bit-reproducible: repeated runs at a fixed seed return
identical metrics. On the PyTorch MPS backend, used for the original
evaluation, it is not. With the seed held fixed at 42, ten repeats on MPS
spanned AUPRC 0.070 – 0.592 (random) and 0.121 – 0.544 (scaffold). The first
MPS run in a fresh process returned AUROC 0.457 and AUPRC 0.070, close to the
originally reported values, and took approximately twice as long as subsequent
runs; this is consistent with first-call compilation behaviour, but that
mechanism is not established here and is not claimed.

All classical results are unaffected. Logistic regression, random forest and
XGBoost are deterministic under this pipeline, and the locked XGBoost values
reproduce bit-identically after the backend change.

The locked GINE result is consequently reported as a distribution over seeds
throughout this manuscript. The original outputs are retained unchanged as a
provenance record.

---

## 3.10 Model comparison and uncertainty

A paired bootstrap of the difference between models on the locked partitions,
using the deterministic seed-42 GINE predictions, gave:

| Partition | Metric | XGBoost − GINE | 95% interval |
|---|---|---|---|
| Random | AUROC | −0.110 | −0.328 to 0.051 |
| Random | AUPRC | −0.118 | −0.387 to 0.117 |
| Scaffold | AUROC | 0.102 | −0.019 to 0.221 |
| Scaffold | AUPRC | 0.140 | −0.237 to 0.520 |

Every interval includes zero, and the point estimates favour different models
on different partitions.

This comparison should in any case be interpreted with caution: a paired
bootstrap resamples the test set and therefore captures sampling uncertainty in
10 positive molecules, but not training-run variance, which for the graph model
is the larger source (section 3.9).

**No claim is made that one molecular representation outperforms the other on
this benchmark.** XGBoost leads on locked point estimates (0.523 and 0.392
against 0.365 and 0.267), and led at the development stage under scaffold
validation, but the intervals are wide, the comparison is unstable across
seeds, and the two were comparable under nested development validation. The
representation question is unresolved by these data.

---

## 3.11 Summary of findings

1. Every repeated structure in ClinTox carries a contradictory toxicity label;
   curating them changed measured performance more than changing model family.
2. Stereochemical encoding helped roughly twice as much under scaffold-separated
   evaluation as under random evaluation.
3. AUROC was nearly insensitive to scaffold novelty while AUPRC fell
   consistently; on this endpoint the choice of metric determined whether a
   generalization gap was observable.
4. On untouched held-out data, fingerprint XGBoost retained 5.6 to 7.6 times
   base-rate enrichment, while missing half of the toxic compounds at the
   operating threshold.
5. The locked graph-network result did not replicate; the discrepancy is
   attributable to backend non-determinism, and single-run deep-model results
   on a dataset of this size are not interpretable without replication.
