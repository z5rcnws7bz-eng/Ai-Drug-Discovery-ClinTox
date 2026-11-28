# Introduction

## Toxicity prediction in drug development

Toxicity contributes to attrition during drug development, motivating computational methods that can help prioritize compounds for experimental investigation [cite:Waring_2015,Harrison_2016,Raies_2016]. Molecular machine learning is one such approach: a model learns associations between molecular representations and a defined endpoint. Its usefulness depends on the endpoint, the quality of the labels, and whether evaluation reflects the chemistry on which predictions will be made.

ClinTox is a widely used molecular benchmark containing clinical-trial toxicity and FDA-approval annotations [cite:Gayvert_2016,Wu_2018]. The CT_TOX endpoint provides an opportunity to study prediction under substantial class imbalance. It is a retrospective trial-outcome label, however, and should not be interpreted as a comprehensive measurement of drug safety or a specific toxicity mechanism.

## Evaluation design and chemical familiarity

Random partitioning can distribute related molecules between training and evaluation sets. Models may then benefit from close chemical analogues, complicating interpretation of their performance on less familiar chemistry [cite:Wallach_2018,Sheridan_2013]. Bemis-Murcko scaffold grouping keeps molecules with the same core framework together and offers a complementary evaluation [cite:Bemis_1996,Wu_2018]. Distinct scaffolds can still contain similar molecular features, so scaffold separation is a proxy for one form of chemical novelty rather than a guarantee of prospective generalization.

Evaluation metrics also answer different questions. AUROC measures the ranking of positives relative to negatives. Precision depends on positive prevalence, so precision-recall summaries help characterize retrieval of rare positive molecules [cite:Davis_2006,Saito_2015]. Reporting both metrics, together with prevalence, is more informative than interpreting either in isolation.

## Curation and training reproducibility

Structure curation can alter the modeling task. Repeated canonical structures with contradictory labels create ambiguous targets for a structure-only predictor [cite:Fourches_2010]. Removing these records changes both the training information and the population being evaluated. An increase in measured performance after exclusion therefore requires careful interpretation.

Training variability adds another source of uncertainty. Graph neural networks trained on small datasets may produce different results across initializations, data orders, or numerical environments [cite:errica2019,shchur2018]. A single seed does not establish the stability of an architectural comparison. Evaluation should distinguish variation across sampled molecules from variation across training runs.

## Objective and scope

This retrospective study examines how dataset curation, chirality encoding, random versus scaffold-grouped evaluation, and repeated training affect measured CT_TOX performance. Logistic regression, random forest, XGBoost, and a GINE graph neural network are considered. The working expectation is that scaffold-grouped evaluation will give lower average precision than random evaluation; the magnitude and consistency of the difference are empirical questions.

The study combines full-dataset cross-validation with final fitted-model evaluations on saved partitions. The saved final-evaluation partitions were excluded from their corresponding final model fits. However, their molecules also appeared in earlier full-dataset analyses used to inform representation and training-duration choices. These evaluations are therefore internal assessments following development reuse, rather than independent locked tests. This distinction is maintained throughout the manuscript.

A subsequent analysis examines the reproducibility of the original GINE result using multiple CPU seeds and fixed-seed MPS repeats. This analysis is exploratory and was undertaken after the original final predictions had been examined. No new architecture, experimentally validated compound, or protein-informed prediction model is introduced.
