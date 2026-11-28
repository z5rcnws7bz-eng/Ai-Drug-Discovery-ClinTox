# Results

## Dataset characteristics

Of 1,484 source records, 1,480 were RDKit-valid. These represented 1,461 unique canonical structures. Nineteen structures appeared twice, and all nineteen duplicate groups contained contradictory CT_TOX labels. Excluding their 38 records removed nineteen positives and nineteen negatives. This is an internal annotation inconsistency; it does not establish which label, if either, is appropriate for each compound.

| Dataset | Records | Negative | Positive | Prevalence |
|---|---|---|---|---|
| Benchmark-faithful | 1,480 | 1,368 | 112 | 7.57% |
| Structure-consistent | 1,442 | 1,349 | 93 | 6.45% |

The benchmark-faithful audit identified 783 unique non-empty Murcko scaffolds, including 600 singleton scaffolds, and 129 acyclic molecules. Fourteen records were multi-fragment, all CT_TOX-positive and FDA_APPROVED-negative. These structures were retained intact. Scaffold group identifiers were disjoint across the saved scaffold partitions, subject to the unique-identifier policy for acyclic molecules.

## Full dataset model comparison

The classical comparison used the full structure-consistent dataset and achiral Morgan fingerprints. Each strategy comprised fifty fold scores per model.

| Model | Random AUROC | Scaffold AUROC | Random AP | Scaffold AP |
|---|---|---|---|---|
| Logistic regression | 0.825 (0.045) | 0.818 (0.049) | 0.441 (0.090) | 0.401 (0.086) |
| Random forest | 0.827 (0.049) | 0.829 (0.053) | 0.400 (0.089) | 0.385 (0.096) |
| XGBoost | 0.862 (0.041) | 0.858 (0.047) | 0.462 (0.083) | 0.433 (0.113) |

Values are mean (standard deviation), not confidence intervals. XGBoost had the highest classical point estimates. Scaffold-grouped AP was lower by 0.040, 0.015 and 0.029 for logistic regression, random forest and XGBoost, respectively. Absolute AUROC differences were at most 0.007 across these three models. This descriptive pattern supports a modest split-associated difference in AP, rather than a demonstrated large loss of generalization or a statistically established model ranking.

## Chemical similarity between partitions

The original frozen development-validation analysis gave the following maximum Tanimoto similarities to the corresponding training set.

| Validation | Mean maximum similarity | Median | Standard deviation | Range |
|---|---|---|---|---|
| Random | 0.504 | 0.477 | 0.207 | 0.167-1.000 |
| Scaffold | 0.447 | 0.453 | 0.168 | 0.157-0.879 |

Random validation contained molecules with greater mean fingerprint similarity to training. The distributions overlapped substantially. Fingerprint similarity of 1.000 does not establish identical stereochemistry or identical molecules. These results characterize the saved development split and do not establish chemical familiarity as the cause of the cross-validation AP differences.

## Sensitivity to dataset construction

The XGBoost curation sensitivity analysis used achiral fingerprints on each complete analysis dataset.

| Dataset | Strategy | Mean AP | AP standard deviation | Mean AP/prevalence |
|---|---|---|---|---|
| Benchmark-faithful | Random | 0.381 | 0.081 | 5.04 |
| Structure-consistent | Random | 0.462 | 0.083 | 7.17 |
| Benchmark-faithful | Scaffold | 0.398 | 0.087 | 5.26 |
| Structure-consistent | Scaffold | 0.433 | 0.113 | 6.72 |

Mean AP was 0.081 higher after curation under random validation and 0.035 higher under scaffold validation. The random difference exceeded the 0.062 AP spread between the classical models; the scaffold difference was smaller than their approximately 0.048 spread. Curation changed training data, evaluation membership and prevalence together. Neither the AP differences nor the AP/prevalence ratios isolate a causal benefit from improved training labels.

## Stereochemical encoding

Enabling chirality changed fingerprints for 671 of 1,442 molecules (46.53%). On matching full-dataset folds, chirality-aware encoding increased mean XGBoost AP by 0.018 under random validation and 0.036 under scaffold validation.

| Strategy | Representation | Mean AUROC | Mean AP | AP standard deviation |
|---|---|---|---|---|
| Random | Achiral | 0.862 | 0.462 | 0.083 |
| Random | Chiral | 0.864 | 0.481 | 0.080 |
| Scaffold | Achiral | 0.858 | 0.433 | 0.113 |
| Scaffold | Chiral | 0.866 | 0.470 | 0.095 |

The larger scaffold-associated increment is a point-estimate pattern. No formal uncertainty interval for the difference between increments was calculated, and no stereochemical mechanism was established. This analysis informed the final XGBoost representation, while including the molecules later used for saved-partition evaluation.

## Graph network development

Nested GINE evaluation also used all 1,442 structure-consistent molecules.

| Strategy | Mean AUROC | Mean AP | AP standard deviation | Selected epochs |
|---|---|---|---|---|
| Random | 0.877 | 0.446 | 0.190 | 47, 91, 37, 29, 36 |
| Scaffold | 0.843 | 0.358 | 0.097 | 38, 26, 10, 55, 20 |

The random AP range was 0.179-0.646; scaffold AP ranged from 0.241 to 0.495. Both performance and selected epoch varied across folds. The GINE procedure used five outer folds rather than the fifty-score repeated classical design, so these summaries are not a matched architectural comparison.

## Saved partition internal evaluations

Final model fits excluded the corresponding saved evaluation indices. Earlier development analyses included those molecules, so the following estimates do not constitute independent locked-test performance.

| Model | Partition | Molecules | Positives | AUROC | AP | AP/prevalence |
|---|---|---|---|---|---|---|
| XGBoost | Random | 145 | 10 | 0.794 | 0.523 | 7.58 |
| XGBoost | Scaffold | 144 | 10 | 0.904 | 0.392 | 5.64 |
| GINE CPU seed mean | Random | 145 | 10 | 0.843 | 0.365 | 5.29 |
| GINE CPU seed mean | Scaffold | 144 | 10 | 0.812 | 0.267 | 3.85 |

For XGBoost, the recorded 95% conditional bootstrap AP intervals were 0.257-0.790 for random evaluation and 0.240-0.720 for scaffold evaluation. Corresponding AUROC intervals were 0.590-0.945 and 0.837-0.960. These wide intervals reflect the limited positive count, while omitting development reuse and other uncertainty sources. The GINE rows are post-hoc means over twenty-one CPU seeds, not the original single-run estimates and not ensemble predictions.

## Probability accuracy and error analysis

The original achiral XGBoost development-validation Brier scores were 0.0545 (random) and 0.0578 (scaffold), with Brier skill scores of 0.151 and 0.106 against the corresponding validation prevalence. At threshold 0.50, this development analysis detected four of ten random-validation positives and five of ten scaffold-validation positives. Mean maximum training similarities were 0.514 versus 0.415 for detected versus missed random positives, and 0.445 versus 0.378 for scaffold positives. These are development-validation observations, not final-model results.

Recalculation from the final chirality-aware XGBoost prediction files gave:

| Partition | TP | FN | FP | TN | Sensitivity | Specificity |
|---|---|---|---|---|---|---|
| Random | 4 | 6 | 8 | 127 | 0.40 | 0.941 |
| Scaffold | 6 | 4 | 8 | 126 | 0.60 | 0.940 |

| Partition | Brier score | Prevalence baseline Brier | Brier skill | Log loss |
|---|---|---|---|---|
| Random | 0.0704 | 0.0642 | -0.096 | 0.254 |
| Scaffold | 0.0654 | 0.0646 | -0.012 | 0.213 |

The final probability forecasts did not improve on the retrospective constant-prevalence reference by Brier score. This result can coexist with positive ranking signal: AP and probability accuracy measure different properties. With ten positives per partition, one additional detected positive changes sensitivity by 0.10.

## Reproducibility of the graph network

The original single-run GINE evaluations produced AP 0.064 for random and 0.150 for scaffold evaluation on MPS. The random run assigned probabilities rounding to 0.000 to all ten positives. CPU repetition of the same model configuration and saved partitions yielded:

| Partition | Original MPS AP | CPU mean AP | CPU AP standard deviation | CPU AP range |
|---|---|---|---|---|
| Random | 0.064 | 0.365 | 0.135 | 0.140-0.632 |
| Scaffold | 0.150 | 0.267 | 0.110 | 0.097-0.479 |

These CPU runs varied seeds over 0-19 plus 42. No CPU random-partition run was at or below the original random AP; four of twenty-one scaffold runs were at or below the original scaffold AP. Recorded fixed-seed CPU repetitions were identical, whereas ten MPS repetitions at seed 42 spanned AP 0.070-0.592 (random) and 0.121-0.544 (scaffold).

The observations demonstrate substantial run variability in the tested MPS implementation and substantial seed variability on CPU. They do not establish a hardware fault, a specific numerical mechanism, or a general property of all MPS or graph-network training.

## Conditional model comparison

The recorded paired-bootstrap comparison of XGBoost with CPU seed-42 GINE predictions gave the following differences. These are conditional on one GINE run and must not be interpreted as comparisons with the twenty-one-seed mean.

| Partition | Metric | XGBoost minus GINE | 95% conditional interval |
|---|---|---|---|
| Random | AUROC | -0.110 | -0.328 to 0.051 |
| Random | AP | -0.118 | -0.387 to 0.117 |
| Scaffold | AUROC | 0.102 | -0.019 to 0.221 |
| Scaffold | AP | 0.140 | -0.237 to 0.520 |

All four intervals included zero. The analysis does not establish superiority of fingerprint or graph representations. The original predictions and later repetitions are retained separately so their provenance remains visible.
