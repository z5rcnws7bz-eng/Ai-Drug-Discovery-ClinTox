# Methods

## Study design and endpoint

This was a retrospective in silico benchmarking study using the public ClinTox dataset and its binary CT_TOX endpoint [cite:Gayvert_2016,Wu_2018]. CT_TOX-positive and CT_TOX-negative refer to the benchmark annotations. FDA_APPROVED was retained for descriptive auditing but was not a model input. Reporting was informed by OECD QSAR guidance and, where applicable, TRIPOD+AI and PROBAST+AI principles; this use does not constitute clinical or regulatory validation [cite:oecd2007,tripod2024,Moons_2025].

## Molecular audit and dataset construction

SMILES were parsed with RDKit and converted to canonical isomeric SMILES [cite:rdkit]. The audit examined parsing validity, molecular fragments, repeated canonical structures, contradictory labels, scaffold groups, and stereochemical information. The benchmark-faithful dataset retained all RDKit-valid records. The structure-consistent dataset excluded all records associated with contradictory canonical structure-label groups; no replacement labels were inferred.

Multi-fragment structures were retained intact. This avoided introducing a largest-fragment rule that would alter a subset composed entirely of positive records in the benchmark-faithful data. Sensitivity to alternative fragment handling was not evaluated.

## Molecular representations

Classical models used 2,048-bit Morgan fingerprints at radius two [cite:Rogers_2010]. Achiral fingerprints were used for the main full-dataset classical comparison. A paired sensitivity analysis compared achiral with chirality-aware fingerprints using the same evaluation folds. Chirality-aware fingerprints were subsequently used for the final XGBoost fits.

The GINE representation encoded atoms with ten features: atomic number, degree, formal charge, total hydrogen count, aromaticity, SP, SP2 and SP3 hybridization indicators, and clockwise and counterclockwise tetrahedral chirality indicators. Bonds had six features: single, double, triple and aromatic bond indicators, conjugation, and ring membership. Molecular weight, LogP, topological polar surface area, hydrogen-bond donors and acceptors, and rotatable bonds were used for exploratory error characterization rather than as the primary XGBoost inputs.

Bemis-Murcko scaffolds were generated with RDKit. Acyclic molecules received unique group identifiers rather than being pooled into one empty-scaffold group. Thus, acyclic molecules are not guaranteed to be chemically dissimilar across partitions. Scaffold-overlap checks refer to the implemented group identifiers.

## Evaluation history and partition reuse

Two distinct evaluation designs were used. First, repeated classical cross-validation, curation sensitivity, chirality sensitivity, and nested GINE validation operated on the complete corresponding analysis dataset. The structure-consistent analyses used all 1,442 molecules. These results are termed full-dataset development analyses.

Second, saved random and scaffold assignments defined final model-fitting and evaluation partitions. Random fitting combined 1,152 training and 145 validation molecules into a 1,297-molecule fitting set, leaving 145 evaluation molecules. Scaffold fitting combined 1,154 training and 144 validation molecules into a 1,298-molecule fitting set, leaving 144 evaluation molecules. Each evaluation partition contained ten positives. Corresponding final fitting and evaluation indices did not overlap; scaffold group identifiers were also disjoint for the scaffold assignment.

The final evaluations are termed saved-partition internal evaluations. They are not independent locked tests: earlier full-dataset chirality and nested GINE analyses included these molecules and informed representation and epoch choices. Split files and some historical artifact filenames retain the word "locked" for provenance; that filename does not establish evaluation independence. No prospective registration is claimed. Post-hoc GINE repetitions and recalculation of probability and threshold metrics are identified separately below.

## Classical models and repeated validation

Logistic regression used C = 1.0, balanced class weights, the liblinear solver, and a maximum of 5,000 iterations. Random forest used 300 trees and balanced_subsample class weighting. XGBoost used 300 estimators, maximum depth four, learning rate 0.05, row and column subsampling fractions of 0.8, and log-loss evaluation [cite:Chen_2016]. Positive class weights for XGBoost were calculated as the negative-to-positive ratio within each fitting fold.

Random evaluation used repeated stratified five-fold cross-validation with ten repeats and random_state = 42. Scaffold evaluation used five-fold StratifiedGroupKFold over seeds 42 through 51. Each design produced fifty scores per classical model. Matching folds were used for the paired chirality comparison. Dataset-curation comparisons used the same evaluation procedure on the two datasets, but did not hold evaluation membership constant across curation conditions.

Final chirality-aware XGBoost models used the stated configuration and seed 42, with positive class weighting computed from the corresponding final fitting partition. Their saved per-molecule predictions were used for the final-evaluation summaries.

## GINE architecture and training

The graph network used a linear atom encoder, three GINE message-passing layers with hidden dimension 64, batch normalization, ReLU, global mean pooling, a 32-unit classification layer, dropout 0.30, and a single-logit output [cite:hu2019,xu2018]. AdamW used learning rate 0.001 and weight decay 0.0001. Binary cross-entropy with logits used positive weighting derived from the training subset.

Nested development evaluation used five outer folds on the full structure-consistent dataset. Each outer training set was divided into an inner fitting subset and an early-stopping subset, using stratified random or scaffold-grouped assignments as appropriate. Inner average precision selected the checkpoint, which was evaluated on the outer fold. This protected the outer fold within each nested run, but the resulting epoch choices were later reused for saved-partition fitting on overlapping molecules.

Final GINE training used fixed durations of 37 epochs for the random assignment and 26 for the scaffold assignment, obtained from median epochs in nested development evaluation. The original single-run final evaluations used Apple Metal Performance Shaders (MPS) when available. Exploratory repetitions held architecture, partitioning, optimizer settings and epoch counts fixed: CPU runs varied seeds over 0 through 19 plus 42, and ten MPS repeats held seed 42 fixed. These distributions describe this implementation and environment; they do not identify a particular backend operation as the cause of variability.

## Performance measures and uncertainty

Discrimination was summarized with AUROC and average precision (AP). AP was computed using scikit-learn's average_precision_score, a recall-weighted precision summary; it is distinct from trapezoidal area under a precision-recall curve. Existing result files use the column name AUPRC for this quantity. This manuscript uses AP consistently. AP divided by prevalence is reported as a descriptive ratio, not as a measured screening-budget enrichment factor.

Cross-validation results are means and standard deviations. Overlapping training sets make fold scores dependent; fifty folds are not fifty independent experiments. Comparisons and the larger scaffold-associated chirality increment are descriptive, without a formal interaction test.

Saved-partition XGBoost confidence intervals were taken from the recorded stratified bootstrap analysis, which resampled positive and negative evaluation molecules separately, with 10,000 resamples and percentile limits at 2.5% and 97.5%. These intervals condition on the saved predictions and observed class counts. They omit development-selection uncertainty and training variability, and molecule resampling does not preserve dependence within chemical families. GINE seed ranges describe training variability on fixed evaluation molecules and are not confidence intervals. Conditional paired-bootstrap comparisons using CPU seed-42 GINE predictions were retained as exploratory comparisons and do not quantify uncertainty over GINE seeds.

## Probability accuracy and error analysis

Historical calibration curves, Brier scores, and similarity/error analyses in notebooks 10 and 11 used achiral XGBoost on the saved training and validation subsets. They are reported as development-validation results and are separated from the final fitted-model evaluations.

For the final chirality-aware XGBoost predictions, Brier score, log loss, and confusion counts were recalculated from the saved per-molecule files without retraining. Threshold metrics use 0.50. Brier skill was calculated against a constant predictor equal to the observed prevalence in that evaluation partition. This is a retrospective reference, not a deployable fitted baseline. Brier score measures overall probability accuracy and does not isolate calibration. No deployment threshold was selected and no calibrated model was fitted in this revision.

Maximum Tanimoto similarity to the corresponding training set was used to characterize molecular familiarity in the original development-validation analyses. Detected and missed positive molecules were compared descriptively at threshold 0.50. Small subgroup sizes preclude mechanistic or causal conclusions.

## Software and reproducibility

The environment specification captured on November 23, 2026 lists Python 3.11.16, RDKit 2026.3.6, NumPy 2.4.6, pandas 3.0.6, SciPy 1.17.1, scikit-learn 1.9.1, XGBoost 3.4.2, PyTorch 2.13.0, PyTorch Geometric 2.8.0.post1, and Matplotlib 3.11.2 [cite:pedregosa2012,paszke2019,fey2019]. This records the captured environment and does not establish the environment of every earlier notebook execution. Saved datasets, split assignments, fold scores, per-molecule final predictions, seed summaries and original outputs preserve the analysis history.

The contextual protein illustration uses the experimentally determined hERG biological assembly from PDB entry 5VA2 [cite:Wang_2017]. It illustrates a proposed target-specific extension in the Discussion. No protein coordinates, docking scores or hERG assay labels were used in the current models.
