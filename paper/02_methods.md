# Methods

## Study Design

This was a retrospective in silico comparative machine-learning study of
molecular toxicity prediction using the publicly available ClinTox benchmark
dataset.[cite:Gayvert_2016,Wu_2018]

The primary objective was to determine how dataset construction, molecular
representation, validation strategy, and model architecture influenced
predictive performance for the binary CT_TOX toxicity endpoint.

The analytical workflow included:

- dataset auditing and molecular validation;
- molecular structure standardization;
- identification of duplicate and conflicting structure-label assignments;
- construction of benchmark-faithful and structure-consistent analysis datasets;
- generation of molecular fingerprints, molecular descriptors, and graph
  representations;
- training and evaluation of classical machine-learning and graph-neural-network
  models;
- random and scaffold-aware validation;
- repeated and nested validation;
- molecular-similarity and prediction-error analyses;
- probability-calibration analysis;
- robustness and sensitivity analyses;
- locked held-out test evaluation; and
- bootstrap estimation of performance uncertainty.

All major model-development decisions were completed before inspection of the
locked held-out test results. No model architecture, molecular representation,
hyperparameter, training duration, or model-selection procedure was modified in
response to locked-test performance.

The study was designed as a computational prediction-model development and
evaluation study rather than a systematic review or clinical validation study.
Reporting and validation procedures were informed by relevant OECD principles
for (Q)SAR model validation, TRIPOD+AI reporting guidance[cite:tripod2024], and PROBAST+AI
principles for prediction-model quality, risk of bias, and applicability.


## Data Source and Prediction Endpoint

The study used the publicly available ClinTox molecular benchmark dataset
[cite:Gayvert_2016,Wu_2018]

ClinTox contains molecular structures represented as SMILES strings together
with binary labels related to clinical toxicity and regulatory approval. The
primary prediction target in this study was CT_TOX.

CT_TOX was treated as a binary classification endpoint:

- CT_TOX = 0: negative class;
- CT_TOX = 1: positive toxicity class.

The FDA_APPROVED variable contained in the source dataset was retained for
descriptive and error-analysis purposes but was not used as the primary
prediction target.

Following molecular parsing and initial validity checks, the benchmark-faithful
analysis dataset contained 1,480 RDKit-valid molecular records, including 112
CT_TOX-positive and 1,368 CT_TOX-negative observations.

A structure-consistent dataset was subsequently constructed after the
structure-level label audit. This dataset contained 1,442 records, including
93 CT_TOX-positive and 1,349 CT_TOX-negative observations.

The resulting CT_TOX prevalence in the structure-consistent dataset was
approximately 6.45%, indicating substantial class imbalance.


## Molecular Standardization and Data-Quality Audit

Molecular processing was performed using RDKit [RDKit citation/version].

Each SMILES string was parsed using RDKit and subjected to a molecular
data-quality audit before model development.

The audit assessed:

- SMILES validity;
- canonical molecular representation;
- number of molecular fragments;
- single-fragment versus multi-fragment structures;
- duplicate canonical structures;
- conflicting labels assigned to identical canonical structures;
- CT_TOX class balance;
- Murcko scaffold identity;
- frequency of empty or acyclic scaffold assignments; and
- molecular stereochemical information.

Of the 1,480 RDKit-valid molecules, 1,466 were single-fragment structures and
14 were multi-fragment structures, corresponding to approximately 0.95% of the
benchmark-faithful dataset.

Canonicalized molecular structures were examined for repeated structures with
inconsistent CT_TOX annotations. Nineteen canonical structures were identified
as having conflicting toxicity labels, involving 38 total records.

These conflicting structure-label assignments were treated as an important
source of potential label noise and were analyzed explicitly rather than being
silently ignored.

The benchmark-faithful dataset was retained as a sensitivity-analysis condition
to preserve the source benchmark as closely as possible.

A second structure-consistent dataset was created for the main modeling
analysis by excluding records involved in contradictory canonical
structure-label assignments.


## Structure-Consistent Dataset Construction

The structure-consistent dataset was designed to reduce ambiguity caused by
identical canonical structures carrying contradictory CT_TOX labels.

All records associated with the 19 conflicting canonical structures were
excluded from the structure-consistent analysis.

This reduced the dataset from 1,480 to 1,442 molecular records.

The removal affected the positive class disproportionately.

The benchmark-faithful dataset contained:

- 1,480 total records;
- 112 CT_TOX-positive records; and
- 1,368 CT_TOX-negative records.

The structure-consistent dataset contained:

- 1,442 total records;
- 93 CT_TOX-positive records; and
- 1,349 CT_TOX-negative records.

Thus, approximately 2.57% of all benchmark records were removed, while
approximately 16.96% of benchmark-positive CT_TOX observations were removed,
compared with approximately 1.39% of benchmark-negative observations.

Because removal of conflicting labels changed both dataset size and endpoint
prevalence, the effect of this cleaning decision was evaluated explicitly in a
dataset-cleaning sensitivity analysis.


## Molecular Representations

Multiple molecular representations were evaluated to determine whether
representation choice influenced predictive performance and generalization.


### Morgan Fingerprints

Circular Morgan fingerprints were generated using RDKit.

The primary fingerprint configuration used:

- radius = 2;
- fingerprint size = 2,048 bits.

Each molecule was converted into a fixed-length binary feature vector.

Fingerprint generation was verified across the analysis dataset, with no
fingerprint-generation failures observed among the benchmark molecules.


### Stereochemistry-Aware Morgan Fingerprints

A second Morgan representation was generated with chirality enabled.

This representation used the same radius and fingerprint dimensionality as the
achiral representation but incorporated stereochemical information during
fingerprint construction.

The effect of chirality was evaluated as a predefined robustness and sensitivity
analysis.

Across the 1,442 structure-consistent molecules, chirality-aware fingerprint
encoding altered the fingerprint representation for 671 molecules,
corresponding to approximately 46.53% of the dataset.


### Molecular Descriptors

Selected RDKit molecular descriptors were calculated for prediction-error
analysis and characterization of correctly and incorrectly classified toxic
compounds.

The descriptors included:

- molecular weight;
- LogP;
- topological polar surface area;
- hydrogen-bond donors;
- hydrogen-bond acceptors; and
- rotatable bonds.

These descriptors were used for post hoc characterization of model behavior and
were not used as the primary input representation for the main XGBoost model.


### Molecular Graph Representation

For graph-neural-network experiments, each molecule was converted into a graph
in which atoms were represented as nodes and chemical bonds as edges.

Each atom was encoded using 10 node features derived from:

- atomic number;
- atom degree;
- formal charge;
- total hydrogen count;
- aromaticity;
- SP hybridization;
- SP2 hybridization;
- SP3 hybridization;
- clockwise tetrahedral chirality; and
- counterclockwise tetrahedral chirality.

Each bond was encoded using six edge features:

- single bond;
- double bond;
- triple bond;
- aromatic bond;
- conjugation status; and
- ring membership.

Graph conversion was verified across all 1,442 structure-consistent molecules.
No graph-conversion failures occurred in the final graph dataset.


## Molecular Scaffold Definition

Bemis-Murcko scaffolds were generated using RDKit.

Scaffold labels were derived from canonical molecular structures and used to
construct chemically separated validation partitions.

For molecules without a non-empty Murcko scaffold, unique acyclic group labels
were assigned so that unrelated acyclic molecules were not automatically treated
as members of a single scaffold family.

The structure-consistent dataset contained approximately 900 scaffold groups
under the final grouping procedure.

Scaffold-aware validation was used to evaluate model behavior when training and
evaluation molecules belonged to different core chemical frameworks.


## Validation and Data Partitioning

Validation design was treated as a central experimental variable.

Random and scaffold-aware partitions were created separately and preserved
throughout the study.

Development-stage validation results were explicitly distinguished from locked
held-out test results.


### Random Validation

Random partitions were stratified by CT_TOX class where appropriate in order to
preserve the highly imbalanced class distribution.

The frozen random development split used during the GINE development analysis
contained:

- 1,152 training molecules, including 73 positives; and
- 145 validation molecules, including 10 positives.

A separate random locked test partition contained 145 molecules, including 10
CT_TOX-positive observations.

The random locked test partition remained unused during model development and
selection.


### Scaffold-Aware Validation

Scaffold-aware partitions grouped molecules according to Murcko scaffold so that
the same scaffold family was not shared between the corresponding training and
evaluation partitions.

The frozen scaffold development split used during GINE development contained:

- 1,154 training molecules, including 73 positives; and
- 144 validation molecules, including 10 positives.

A separate scaffold locked test partition contained 144 molecules, including
10 CT_TOX-positive observations.

The scaffold locked test partition remained untouched throughout model
development.


### Repeated Validation

Classical machine-learning models were evaluated using repeated validation to
measure performance variability across multiple resampled partitions.

Both random and scaffold-based validation strategies were examined.

Performance was summarized using the mean and standard deviation across
repeated evaluations.


### Nested GINE Validation

Because graph neural networks exhibited substantial training variability,
development-stage GINE performance was evaluated using nested cross-validation.

For each outer fold:

1. the outer validation fold was held completely separate;
2. the outer training data were divided into an internal training subset and an
   internal early-stopping subset;
3. model training was performed using only the internal training subset;
4. training duration was selected using internal-validation AUPRC; and
5. the selected model was evaluated once on the untouched outer validation fold.

Random nested validation used stratified outer folds and stratified internal
early-stopping partitions.

Scaffold nested validation used scaffold-aware grouped partitioning for both the
outer validation split and the internal early-stopping split.

This design prevented outer-fold performance from directly determining the
selected training epoch.


### Locked Held-Out Test Evaluation

Final model evaluation was performed using test partitions that were reserved
before final model fitting.

For the random evaluation:

- development set = 1,297 molecules;
- locked test set = 145 molecules;
- locked test positives = 10.

For scaffold evaluation:

- development set = 1,298 molecules;
- locked test set = 144 molecules;
- locked test positives = 10.

No overlap was present between development and corresponding test indices.

The locked test sets were not used for:

- model selection;
- molecular representation selection;
- hyperparameter optimization;
- early stopping;
- threshold selection; or
- training-duration selection.

Once locked-test performance was observed, no model configuration was changed.


## Prediction Models

Four primary model families were evaluated:

- Logistic Regression;
- Random Forest;
- XGBoost; and
- a GINE graph neural network.

The first three models used fixed-length molecular representations, whereas GINE
operated directly on molecular graphs.


### Logistic Regression

Logistic Regression was used as a relatively simple linear baseline for binary
toxicity prediction.

The model was trained on Morgan fingerprint features and evaluated under the
same development-validation framework used for the other classical models.

Class imbalance was addressed within the model-training strategy as appropriate
for the experiment.


### Random Forest

Random Forest was used as a nonlinear ensemble baseline.

The model operated on molecular fingerprint representations and was evaluated
under both random and scaffold-aware validation.

Random Forest provided a comparison between a tree-based ensemble method and
both linear and gradient-boosted alternatives.


### XGBoost

XGBoost was evaluated as the primary gradient-boosted decision-tree model.

The final locked XGBoost configuration used:

- n_estimators = 300;
- max_depth = 4;
- learning_rate = 0.05;
- subsample = 0.8;
- colsample_bytree = 0.8;
- evaluation metric = log loss; and
- random seed = 42.

The final model used chirality-aware Morgan fingerprints with:

- radius = 2;
- 2,048 fingerprint bits; and
- chirality enabled.

The chirality-aware representation was selected during development-stage
sensitivity analysis before locked-test evaluation.

For each final locked evaluation, class weighting was calculated using only the
corresponding development partition.


### GINE Graph Neural Network

The graph model used the Graph Isomorphism Network with Edge features (GINE)
architecture implemented in PyTorch and PyTorch Geometric
[PyTorch/PyG citations and versions].[cite:hu2019,xu2018]

The network contained:

- a linear node encoder;
- three GINE message-passing layers;
- hidden dimension = 64;
- Batch Normalization after each graph-convolution layer;
- ReLU activation;
- global mean pooling;
- a 32-unit hidden classification layer;
- dropout = 0.30; and
- a single-logit binary classification output.

The model contained approximately 29,505 trainable parameters.

Optimization used AdamW with:

- learning rate = 0.001; and
- weight decay = 0.0001.

Binary cross-entropy with logits was used as the training objective.

Training was accelerated using Apple Metal Performance Shaders (MPS) when
available.


## GINE Training-Duration Selection

Development-stage GINE models used internal validation and early stopping based
on AUPRC.

For the final locked-test experiment, early stopping was not performed against
the locked test set.

Instead, training duration was fixed in advance using the median selected epoch
from nested development validation.

The final training durations were:

- 37 epochs for the random locked-test model; and
- 26 epochs for the scaffold locked-test model.

The final GINE models were then retrained on their complete corresponding
development partitions for the predetermined number of epochs and evaluated once
on the locked test partitions.


## Class Imbalance

CT_TOX was highly imbalanced, with the positive toxicity class representing only
a small fraction of molecules.

Class imbalance was addressed during XGBoost and GINE training using a positive
class weight derived exclusively from the relevant training or development
partition.

The positive class weight was calculated as:

positive class weight = number of negative observations / number of positive observations

For example, the final XGBoost development partitions produced class weights of
approximately:

- 14.63 for random development; and
- 14.64 for scaffold development.

Training-partition-derived weighting prevented information from evaluation or
test labels from entering the model-fitting process.


## Model Performance Measures

The primary discrimination metrics were:

- area under the receiver operating characteristic curve (AUROC); and
- area under the precision-recall curve (AUPRC).

Because CT_TOX was highly imbalanced, AUPRC was treated as particularly
important for interpretation.

AUPRC was additionally considered relative to positive-class prevalence, since
the expected precision-recall baseline depends on endpoint prevalence.

Additional probability-based metrics included:

- Brier score; and
- log loss.

For development-stage experiments, metrics were summarized across repeated or
nested validation folds using means and standard deviations where appropriate.


## Probability Calibration

Probability calibration was evaluated for the XGBoost model.

Calibration analyses compared predicted toxicity probabilities with observed
toxicity frequencies across probability bins.

Calibration performance was additionally quantified using:

- Brier score;
- baseline Brier score;
- Brier skill score; and
- log loss.

For one frozen development analysis, the random-validation model produced a
Brier score of approximately 0.0545, while the scaffold-validation model
produced a Brier score of approximately 0.0578.

Calibration curves were interpreted cautiously because the number of positive
toxicity observations within individual validation partitions was small.


## Molecular Similarity Analysis

Chemical similarity between evaluation molecules and the training data was
quantified using fingerprint-based Tanimoto similarity.

For each evaluation molecule, the maximum similarity to molecules in the
corresponding training set was calculated.

Similarity was compared with:

- model prediction error;
- detected versus missed toxic compounds; and
- validation strategy.

Spearman rank correlation was used to examine associations between maximum
training-set similarity and absolute prediction error.

Analyses were stratified by CT_TOX class because relationships between chemical
similarity and prediction error could differ between positive and negative
molecules.


## Prediction-Error Analysis

False-negative toxic compounds were examined separately because failure to
identify toxicity-positive molecules is particularly relevant to drug-safety
screening.

For both random and scaffold validation, false-negative compounds were compared
with correctly detected toxic compounds.

Analyses considered:

- predicted toxicity probability;
- maximum similarity to training molecules; and
- molecular descriptors including molecular weight, LogP, TPSA, hydrogen-bond
  donors, hydrogen-bond acceptors, and rotatable bonds.

The analysis was exploratory and was used to characterize error patterns rather
than establish causal molecular mechanisms.


## Robustness and Sensitivity Analyses

Multiple sensitivity analyses were conducted before locked-test evaluation.


### Dataset-Cleaning Sensitivity

Model performance was compared between:

- the benchmark-faithful ClinTox dataset; and
- the structure-consistent dataset after exclusion of contradictory
  structure-label assignments.

For random validation, mean AUPRC increased from approximately 0.3811 in the
benchmark-faithful dataset to 0.4621 in the structure-consistent dataset.

For scaffold validation, mean AUPRC increased from approximately 0.3983 to
0.4335.

These analyses were used to quantify the sensitivity of conclusions to
structure-level label curation.


### Chirality Sensitivity

Achiral and chirality-aware Morgan fingerprints were compared using otherwise
consistent modeling procedures.

For random validation:

- achiral mean AUPRC = 0.4621;
- chiral mean AUPRC = 0.4805.

For scaffold validation:

- achiral mean AUPRC = 0.4335;
- chiral mean AUPRC = 0.4695.

The chirality-aware representation was therefore selected for the final
XGBoost locked-test evaluation before the test partitions were opened.


### Architecture Sensitivity

Classical fingerprint-based models were compared descriptively with the GINE
graph-neural-network model.

During development, the nested GINE analysis produced:

Random validation:
- mean AUROC = 0.8768;
- mean AUPRC = 0.4457.

Scaffold validation:
- mean AUROC = 0.8430;
- mean AUPRC = 0.3577.

These development-stage estimates were not interpreted as final generalization
performance.


## Locked-Test Performance Evaluation

The final chirality-aware XGBoost models achieved:

Random held-out test:
- AUROC = 0.7941;
- AUPRC = 0.5228.

Scaffold held-out test:
- AUROC = 0.9045;
- AUPRC = 0.3919.

The final GINE models achieved:

Random held-out test:
- AUROC = 0.4489;
- AUPRC = 0.0644.

Scaffold held-out test:
- AUROC = 0.7664;
- AUPRC = 0.1501.

These values were recorded without subsequent modification of model
configuration.


## Bootstrap Uncertainty Analysis

Because each locked test partition contained only 10 CT_TOX-positive molecules,
bootstrap resampling was used to quantify uncertainty around final performance
estimates.

Stratified bootstrap sampling preserved the number of positive and negative
molecules in each test set.

Ten thousand bootstrap samples were generated for each final model/test
combination.

For each bootstrap sample, AUROC and AUPRC were recalculated.

Two-sided 95% bootstrap intervals were estimated using the 2.5th and 97.5th
percentiles of the bootstrap distributions.

The resulting approximate intervals were:

XGBoost, random test:
- AUROC = 0.7941, 95% bootstrap interval approximately 0.5904–0.9452;
- AUPRC = 0.5228, 95% bootstrap interval approximately 0.2587–0.7902.

XGBoost, scaffold test:
- AUROC = 0.9045, 95% bootstrap interval approximately 0.8373–0.9604;
- AUPRC = 0.3919, 95% bootstrap interval approximately 0.2339–0.7200.

GINE, random test:
- AUROC = 0.4489, 95% bootstrap interval approximately 0.3119–0.5941;
- AUPRC = 0.0644, 95% bootstrap interval approximately 0.0556–0.1109.

GINE, scaffold test:
- AUROC = 0.7664, 95% bootstrap interval approximately 0.6612–0.8597;
- AUPRC = 0.1501, 95% bootstrap interval approximately 0.1118–0.2769.


## Paired Bootstrap Model Comparison

Because XGBoost and GINE generated predictions for the same held-out molecules,
paired bootstrap resampling was used to estimate uncertainty in model-performance
differences.

For each bootstrap sample, the same resampled molecules were used to calculate
the XGBoost and GINE metrics.

The difference was defined as:

XGBoost performance - GINE performance.

Approximate paired-bootstrap results were:

Random test:
- AUROC difference approximately +0.346;
- 95% bootstrap interval approximately +0.147 to +0.516;
- AUPRC difference approximately +0.457;
- 95% bootstrap interval approximately +0.181 to +0.709.

Scaffold test:
- AUROC difference approximately +0.138;
- 95% bootstrap interval approximately +0.012 to +0.278;
- AUPRC difference approximately +0.271;
- 95% bootstrap interval approximately +0.026 to +0.560.

These bootstrap intervals were used to characterize uncertainty in model
differences and were not interpreted as formal hypothesis-test p-values.


## Applicability and Chemical-Space Analysis

Model applicability was investigated using molecular scaffold structure and
fingerprint similarity to training compounds.

Scaffold-separated evaluation was used as a practical test of prediction on
structurally less familiar chemical frameworks.

Maximum Tanimoto similarity to the corresponding training set was used as a
continuous measure of chemical familiarity.

The study does not claim a formally regulatory-qualified QSAR applicability
domain.

Instead, scaffold novelty, molecular similarity, and error analysis were used to
characterize circumstances in which predictions were more or less supported by
the available training chemistry.


## Software and Computational Environment

The analysis was implemented in Python 3.11.

Core software included:

- RDKit for molecular processing, canonicalization, fingerprints, descriptors,
  and Murcko scaffolds;[cite:rdkit]
- NumPy for numerical operations;
- pandas for tabular data processing;
- scikit-learn for classical modeling, validation, and performance metrics;[cite:pedregosa2012]
- XGBoost for gradient-boosted tree modeling;[cite:Chen_2016]
- PyTorch for neural-network training;[cite:paszke2019]
- PyTorch Geometric for molecular graph neural networks;[cite:fey2019]
- SciPy for statistical analyses; and
- Matplotlib for visualization.

Development was performed in Visual Studio Code using Jupyter notebooks for
experimental analysis.

Graph-neural-network computation used Apple Metal Performance Shaders when
available.

The analysis repository was organized into separate directories for:

- raw and processed data;
- computational notebooks;
- generated figures;
- analysis results;
- source code;
- references; and
- manuscript materials.

Exact package versions and the final computational environment will be reported
from the project environment specification before manuscript submission.


## Reproducibility and Artifact Preservation

Intermediate and final analysis artifacts were saved throughout the workflow.

Saved artifacts included:

- processed datasets;
- split assignments;
- molecular fingerprints;
- model-validation scores;
- calibration results;
- molecular-similarity analyses;
- prediction-error tables;
- GINE training histories;
- locked-test predictions;
- bootstrap confidence intervals;
- paired-bootstrap model comparisons;
- publication tables; and
- publication figures.

Locked test predictions were stored at the individual-molecule level together
with dataset indices, canonical SMILES strings, true CT_TOX labels, and predicted
probabilities.

Primary publication figures were saved as 300-DPI PNG files.

The final repository will include sufficient environment, configuration, code,
and artifact information to reproduce the major analyses where permitted by the
underlying dataset license.


## Reporting and Methodological Guidance

The manuscript was prepared with reference to complementary reporting and
validation frameworks.

OECD principles for (Q)SAR model validation[cite:oecd2007] informed consideration of:

- endpoint definition;
- algorithm transparency;
- model applicability;
- robustness and predictivity; and
- cautious mechanistic interpretation.

TRIPOD+AI informed reporting of prediction-model development, evaluation,
performance measures, data partitioning, and open-science practices.

PROBAST+AI principles[cite:Moons_2025] informed assessment of potential risk of bias related to:

- data source;
- molecular predictors;
- outcome definition; and
- statistical analysis.

These frameworks were used as methodological and reporting guides. The present
study does not claim formal regulatory validation or regulatory qualification of
the resulting models.