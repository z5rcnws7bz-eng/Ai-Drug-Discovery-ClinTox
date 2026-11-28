# Discussion

## Interpretation of the findings

The most direct findings concern this benchmark's sensitivity to analysis choices. Nineteen duplicated canonical structures had contradictory CT_TOX annotations. Curation was associated with higher mean AP, chirality-aware fingerprints gave higher mean AP on matching folds, and scaffold-grouped AP was modestly lower than random AP across the classical models. The graph-network repetitions showed that a single training result was insufficient to characterize this implementation's performance.

These findings support careful reporting of molecular benchmarks. They do not establish a model suitable for clinical safety decisions, a generally superior molecular representation, or a causal explanation of the observed split differences.

## Curation and the changing prediction task

The contradictory structures expose ambiguity for a model whose inputs are molecular structure alone. They may reflect annotation errors, heterogeneous source definitions, or outcome context omitted from the predictors. Resolving that ambiguity would require source-level adjudication rather than assuming that one record supplies the correct label [cite:Gayvert_2016,Fourches_2010].

The 0.081 random-validation curation difference exceeded the 0.062 spread across the classical models. This comparison does not extend to scaffold validation, where the 0.035 curation difference was smaller than the approximately 0.048 model spread. Moreover, curation changed evaluation membership as well as training information. The strongest defensible claim is that dataset construction materially changed the measured result in these experiments. A comparison on a common, unambiguous evaluation set would better isolate the contribution of training-data curation.

## Metrics and chemical familiarity

Small AUROC changes accompanied consistently lower classical AP under scaffold grouping. These metrics quantify different ranking properties; one result does not invalidate the other. Reporting AP together with AUROC and prevalence makes the observed pattern clear [cite:Davis_2006,Saito_2015]. AP/prevalence ratios are descriptive comparisons with a reference level, not evidence that a particular experimental budget would yield an equivalent enrichment.

The development similarity analysis is compatible with greater chemical familiarity under random splitting, but it does not identify the cause of the AP gap. Likewise, the larger chirality-associated increment under scaffold grouping is a hypothesis-generating pattern. Demonstrating a differential chirality benefit would require an appropriate paired uncertainty analysis. Neither result establishes a molecular toxicity mechanism.

## Evaluation independence

Final fitting and evaluation indices were separated, but the final evaluation molecules had already participated in full-dataset analyses used for representation and training-duration decisions. The saved-partition estimates therefore assess fitted models after development reuse. They cannot support the stronger claim that performance survived an untouched, independently locked evaluation.

The absence of a dated prospective registration also limits claims about prespecification. A reproducible saved split is useful, but it is distinct from independent evaluation. Future work should place all choices inside outer validation folds or use a newly acquired, compatible external dataset after the pipeline has been frozen.

## Training variability and architectural comparisons

GINE performance varied across CPU seeds and across fixed-seed MPS repetitions. This is an empirical reproducibility finding for the implementation and environment studied. Changing the backend while also changing seeds cannot by itself isolate a unique cause of the original run. The fixed-seed repetitions provide more direct evidence that a seed alone did not determine the MPS result.

The CPU seed range and a test-molecule bootstrap quantify different uncertainty sources and should remain separate. Neither provides complete uncertainty over development selection, chemical sampling and training. A future matched comparison should use the same outer partitions, comparable model-selection budgets, multiple training seeds, and uncertainty estimates that respect chemical grouping [cite:errica2019,shchur2018]. Current results do not resolve whether fingerprints or graph representations are preferable.

## Probability accuracy and practical implications

The final XGBoost scores showed ranking signal on the saved evaluation partitions, but Brier scores were slightly worse than the retrospective prevalence reference. At threshold 0.50, sensitivity was 0.40 and 0.60. These observations do not establish calibrated risks or a useful deployment threshold. Ranking performance alone also does not demonstrate that a screening program would save experiments or improve safety outcomes.

The work is relevant to AI-assisted drug discovery and development as an evaluation study of a molecular prediction task. Its practical contribution is identifying conditions that change benchmark interpretation. Application to experimental prioritization would require independent evaluation with compatible labels and a defined screening objective.

## Proposed target specific extension

A future study could investigate a defined liability such as hERG channel inhibition with endpoint-specific assay data. The experimental hERG structure shown in Figure 6 provides biological context for that proposal [cite:Wang_2017]. It does not explain the current CT_TOX predictions, and the present study contains no protein-informed modeling or docking results. Such an extension would require its own dataset curation, controls, and independent evaluation. A structural rendering illustrates a possible direction; it does not strengthen the current empirical evidence by itself.
