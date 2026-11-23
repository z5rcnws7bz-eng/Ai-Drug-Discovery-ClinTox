# Reporting and Validation Framework

## Study Classification

This study is a retrospective in silico comparative molecular machine-learning
benchmarking and validation study using the publicly available ClinTox dataset.

The study develops and evaluates molecular toxicity prediction models for the
CT_TOX endpoint using multiple representations, model architectures, and
validation strategies.

The manuscript is informed by three complementary methodological frameworks:

1. OECD principles for validation of (Q)SAR models
2. TRIPOD+AI reporting guidance for prediction-model studies
3. PROBAST+AI principles for model-development quality, risk of bias, and applicability

These frameworks are used as methodological and reporting guides rather than
claims of formal regulatory validation.


# OECD (Q)SAR Validation Mapping

## Principle 1 — Defined Endpoint

Endpoint:
CT_TOX toxicity classification from the ClinTox dataset.

Task:
Binary molecular toxicity classification.

The endpoint definition, class prevalence, dataset provenance, and label-quality
issues will be explicitly reported.


## Principle 2 — Unambiguous Algorithm

Models evaluated:

- Logistic Regression
- Random Forest
- XGBoost
- GINE graph neural network

The manuscript will report:

- molecular representations
- model architecture
- hyperparameters
- class weighting
- preprocessing
- random seeds
- training procedures
- software versions


## Principle 3 — Defined Applicability Domain

Applicability will be investigated using:

- Murcko scaffold membership
- random versus scaffold-separated validation
- maximum Tanimoto similarity to training molecules
- similarity-stratified prediction error
- molecular descriptor analysis of detected and missed toxic compounds

This study does not claim a formally regulatory-qualified applicability domain.
Rather, chemical similarity and scaffold novelty are used to characterize where
model predictions are more or less supported by the development data.


## Principle 4 — Goodness-of-Fit, Robustness, and Predictivity

Model performance is evaluated using:

- AUROC
- AUPRC
- Brier score
- log loss
- calibration analysis
- repeated validation
- nested cross-validation
- scaffold-aware validation
- locked held-out testing
- bootstrap confidence intervals
- paired bootstrap comparisons

Locked held-out partitions were not used for model selection or tuning.


## Principle 5 — Mechanistic Interpretation

The project does not claim a complete mechanistic toxicology explanation.

Interpretability is instead approached through:

- molecular similarity
- molecular descriptors
- stereochemical sensitivity
- scaffold-level behavior
- false-negative analysis

Any mechanistic interpretation will be presented cautiously and distinguished
from predictive association.


# TRIPOD+AI Reporting Mapping

## Title and Abstract

The title will clearly identify the work as a molecular machine-learning
prediction and validation study.

The abstract will report:

- dataset
- endpoint
- model types
- validation design
- sample size
- primary performance metrics
- locked-test results
- major limitations


## Introduction

The introduction will describe:

- importance of early toxicity prediction
- use of molecular ML in drug development
- limitations of random validation
- importance of scaffold generalization
- risks from dataset quality and representation choices
- study objective and research question


## Methods

The Methods section will explicitly report:

- data source
- inclusion/exclusion and cleaning procedures
- endpoint definition
- molecular standardization
- duplicate/conflicting-label handling
- molecular representations
- model algorithms and hyperparameters
- random and scaffold splitting
- nested validation
- class imbalance handling
- calibration
- model-selection procedures
- locked-test protocol
- performance metrics
- uncertainty analysis
- software environment
- code/data availability


## Results

Results will distinguish:

1. dataset characteristics
2. development-stage model performance
3. robustness and sensitivity analyses
4. chirality effects
5. graph-neural-network performance
6. locked held-out performance
7. uncertainty estimates

Development results will never be presented as equivalent to final locked-test
generalization estimates.


## Open Science

The manuscript should report:

- public dataset source
- repository URL when available
- package/environment specification
- code availability
- experiment configuration
- generated split assignments
- saved predictions and results
- random seeds


## Discussion

The Discussion will address:

- interpretation of results
- divergence between development and locked-test performance
- dataset-size limitations
- class imbalance
- limited number of positive test examples
- applicability to other chemical datasets
- lack of prospective or external experimental validation
- implications for molecular ML benchmarking


# PROBAST+AI Self-Audit

## Domain 1 — Data Source

Questions:

- Is ClinTox appropriate for the study objective?
- Are exclusions and cleaning transparent?
- Could selection or label-cleaning choices bias performance?
- Is the dataset representative of the intended use?

Primary limitation:
ClinTox is a relatively small benchmark dataset and may not represent prospective
drug-development chemical space.


## Domain 2 — Predictors

Predictors include molecular fingerprints, descriptors, and molecular graphs.

Questions:

- Were predictors derived without test-set information?
- Were preprocessing procedures identical across partitions?
- Was stereochemistry handled consistently?
- Could representation choices introduce information leakage?


## Domain 3 — Outcome

Outcome:
CT_TOX binary toxicity label.

Questions:

- Is the label definition sufficiently clear?
- Are contradictory structure-label assignments documented?
- Could endpoint noise affect apparent model performance?


## Domain 4 — Analysis

Questions:

- Were training and evaluation data separated?
- Was class imbalance addressed appropriately?
- Was model selection separated from final evaluation?
- Were hyperparameters selected without using locked test data?
- Was performance uncertainty quantified?
- Were both discrimination and calibration considered?
- Were small positive sample counts acknowledged?

Risk-mitigation measures include:

- frozen held-out partitions
- scaffold-aware evaluation
- nested GINE evaluation
- repeated validation
- calibration analysis
- bootstrap confidence intervals
- paired bootstrap comparisons


# Reporting Language

The manuscript will avoid claims such as:

- "AI determines whether a drug is safe"
- "the model predicts clinical safety"
- "the GNN failed universally"

Preferred language:

- "predicts the ClinTox CT_TOX endpoint"
- "evaluates molecular toxicity classification"
- "generalization within this dataset"
- "performance on scaffold-separated chemical space"
- "held-out predictive performance"
- "results require validation on independent datasets"



