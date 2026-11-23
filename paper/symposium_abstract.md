# Symposium abstract

Jace E. Roman — Temple University

**Status:** draft, 2026-11-23. Every figure below is read from `results/`; see
the verification note at the end. Word limit not yet known — three lengths are
provided. Confirm the symposium's limit and trim to the nearest one.

---

## Title

**Does molecular machine learning generalize to new chemistry? A
locked-protocol benchmark of clinical toxicity prediction on ClinTox**

*Considered and not chosen (2026-11-23):* a replication-led framing, e.g.
"Metric choice and data curation, not model architecture, determine measured
generalization in molecular toxicity prediction". See the framing note below.

---

## Version A — 299 words

Early prediction of clinical toxicity is central to drug development, and
molecular machine-learning models are routinely benchmarked
against it. Most benchmarks report performance on randomly split data, which
can distribute structurally related compounds across training and evaluation
sets. We asked how much measured performance survives chemically stricter
evaluation under a protocol fixed before held-out data were examined.

Auditing the ClinTox benchmark (CT_TOX endpoint), we found 19 duplicated
canonical structures, all carrying contradictory toxicity labels. Removing the 38 affected records gave a structure-consistent
set of 1,442 molecules (93 positive, 6.45%). We compared logistic regression,
random forest, XGBoost (2,048-bit Morgan fingerprints, radius 2,
chirality-aware) and a GINE graph neural network under repeated stratified
random and repeated Bemis-Murcko scaffold-grouped cross-validation (5 folds,
10 seeds). Held-out partitions were frozen before model development and
evaluated once.

Curation raised mean AUPRC by 0.081 under random and 0.035 under scaffold
validation, exceeding any difference between model families. Chirality-aware
fingerprints helped twice as much under scaffold (+0.036) as random validation
(+0.018). AUROC differed by at most 0.007 between
strategies while AUPRC fell consistently: the choice of metric, not of model,
determined whether a generalization gap was visible. On the locked partitions
(145 and 144 molecules, 10 positives each), XGBoost reached AUPRC 0.523 and
0.392, 7.6 and 5.6 times the base rate.

The locked graph-network result did not replicate: rerunning the identical
protocol across 21 seeds on a deterministic backend gave AUPRC 0.365 (SD 0.135)
and 0.267 (SD 0.110), against reported values of 0.064 and 0.150; with the seed
held fixed, ten repeats on a non-deterministic backend spanned 0.070 to 0.592.

Limitations are substantial: one small retrospective benchmark with noisy
labels, ten positives per locked partition, sensitivity of 0.40 to 0.50, and no
external or prospective validation. These results characterise the ClinTox
CT_TOX endpoint, not clinical drug safety.

---

## Version B — 250 words

Molecular machine-learning models for clinical toxicity are usually
benchmarked on randomly split data, which can place structurally related
compounds in both training and evaluation sets. We asked how much measured
performance survives chemically stricter evaluation under a protocol fixed
before held-out data were examined.

Auditing the ClinTox benchmark (CT_TOX endpoint) we found 19 duplicated
canonical structures, all carrying contradictory labels; removing the 38
affected records gave 1,442 molecules (93 positive, 6.45%). Logistic
regression, random forest, XGBoost (chirality-aware Morgan fingerprints) and a
GINE graph neural network were compared under repeated random and repeated
Bemis-Murcko scaffold-grouped cross-validation. Held-out partitions were frozen
before development and evaluated once.

Curation raised mean AUPRC by 0.081 under random and 0.035 under scaffold
validation, exceeding any difference between model families. Chirality helped
twice as much under scaffold validation (+0.036) as random (+0.018).
AUROC differed by at most 0.007 between strategies while AUPRC fell
consistently: the choice of metric, not of model, determined whether a
generalization gap was visible. On the locked partitions (145 and 144
molecules, 10 positives each) XGBoost reached AUPRC 0.523 and 0.392, 7.6 and
5.6 times the base rate. The graph-network result did not replicate: rerunning
the identical protocol across 21 seeds gave AUPRC 0.365 (SD 0.135) and 0.267
(SD 0.110) against reported values of 0.064 and 0.150, traced to backend
non-determinism.

Limitations: one small retrospective benchmark with noisy labels, ten
positives per locked partition, sensitivity 0.40 to 0.50, and no external
validation. These results characterise the ClinTox CT_TOX endpoint, not
clinical drug safety.

---

## Version C — 150 words

Molecular machine-learning models for clinical toxicity are usually benchmarked
on randomly split data, which can place structurally related compounds in both
training and evaluation sets. Using the ClinTox CT_TOX endpoint, we compared
random and Bemis-Murcko scaffold-grouped cross-validation across four
architectures under a protocol frozen before any held-out data were examined.

An audit found 19 duplicated structures, all with contradictory labels;
removing them raised mean AUPRC by 0.081, more than any difference between
models. Chirality-aware fingerprints helped twice as much under
scaffold validation. AUROC shifted by at most 0.007 between strategies while
AUPRC fell consistently, so metric choice rather than model choice determined
whether a generalization gap appeared. On locked partitions XGBoost reached
AUPRC 0.523 and 0.392, 7.6 and 5.6 times the base rate; the graph-network
result did not replicate across seeds.

With ten positives per partition, one retrospective benchmark and no external
validation, these results characterise the ClinTox endpoint only.

---

## Notes before you submit

**Check these against the call for abstracts:**

- Word limit. Versions are 299 / 250 / 150 words (body only, excluding title).
- Whether a structured format is required (Background / Methods / Results /
  Conclusions). All three versions follow that order and can be relabelled.
- Whether references, figures or keywords are permitted.
- Author list and affiliation format, and whether a faculty mentor must be
  listed as an author or sponsor. **This has not been decided.**

**Suggested keywords, if allowed:** molecular machine learning; toxicity
prediction; scaffold splitting; model generalization; reproducibility; ClinTox.

**Framing — decided 2026-11-23.** These drafts lead on the generalization
question and carry the replication failure as the final result. A
replication-led framing was considered and rejected: the study was designed
around the generalization question, and the scaffold-versus-random comparison
is what the locked protocol was built to test. The replication finding stays as
the closing result in all three versions, including the 150-word one, rather
than being cut for length.

If a reviewer or mentor pushes back, the counter-argument is that scaffold
splits being harder than random splits is already established in the
literature, whereas a pre-registered result caught failing to replicate is
less common. That argument was heard and not taken.

**Language.** Follows the reporting rules in
`paper/00_reporting_and_validation_framework.md`: no claim that the model
predicts clinical safety, performance described as being on the CT_TOX
endpoint, and the absence of external and prospective validation stated
explicitly.

---

## Verification

Every number above was read from the result tables on 2026-11-23:

| Claim | Source |
|---|---|
| 1,484 raw; 4 RDKit-invalid; 19 duplicates, all conflicting | `results/dataset_audit_summary.csv` |
| 1,442 molecules, 93 positive, 6.45% | `data/processed/clintox_structure_consistent.csv` |
| Curation +0.081 random, +0.035 scaffold | `results/dataset_cleaning_sensitivity_summary.csv` |
| Chirality +0.018 random, +0.036 scaffold | `results/publication_chirality_sensitivity_table.csv` |
| Max AUROC shift 0.007; all AUPRC deltas positive | `results/classical_model_comparison.csv` |
| XGBoost locked 0.523 / 0.392; 7.6x / 5.6x prevalence | `results/publication_master_locked_test_table.csv` |
| 145 / 144 test molecules, 10 positives each | `results/publication_master_locked_test_table.csv` |
| GINE reruns 0.365 (SD 0.135), 0.267 (SD 0.110), n=21 | `results/gine_locked_multiseed_summary.csv` |
| Originally reported 0.064 / 0.150 | `results/archive_original_mps_run/` |
| Fixed-seed backend range 0.070-0.592 | `results/gine_locked_multiseed_summary_mps_fixedseed.csv` |
| Sensitivity 0.40 / 0.50 | `results/xgboost_error_analysis_summary.csv` |
