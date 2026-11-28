# Limitations

## Data and endpoint

The study uses one small retrospective benchmark, with 93 positive records after curation. Contradictory duplicate labels demonstrate internal annotation inconsistency, but do not quantify label error among unique structures. Exclusion removes ambiguous and potentially difficult examples, changing the target population. CT_TOX is a trial-outcome annotation rather than a mechanistic toxicity assay or comprehensive drug-safety endpoint. Results should not be transferred to early-discovery chemistry without supporting data.

## Evaluation and uncertainty

Full-dataset development analyses included the molecules subsequently used in saved-partition evaluation. Representation and epoch choices informed by those analyses prevent describing the final estimates as untouched locked-test results. Repeated cross-validation scores are dependent. Ten positives in each final evaluation partition produce imprecise estimates. Conditional bootstraps omit development selection and training variability, and molecule-level resampling may underestimate uncertainty associated with related chemical families. Seed ranges describe a different uncertainty source and are not confidence intervals. The random and scaffold evaluation partitions contain different molecules, so their point-estimate difference cannot be attributed solely to split strategy.

## Models and interpretation

The classical comparison uses one fingerprint family, one radius and one bit length. GINE has a different development evaluation design from the classical models. CPU seed variability and fixed-seed MPS variability limit single-run interpretation; the responsible numerical mechanism was not isolated. Selected epochs varied across nested folds. No uncertainty test establishes that chirality helps more under one splitting strategy. Fragment-policy sensitivity and potential shortcuts associated with the all-positive multi-fragment subset were not evaluated. Curation comparisons changed evaluation membership, and no controlled estimate isolates a training-label benefit.

## Applicability and reproducibility

Final probability accuracy did not exceed the retrospective prevalence reference by Brier score. No calibrated model, independent operating-threshold validation, external evaluation, prospective experiment, or formal applicability domain was established. Molecular similarity and error subgroups are descriptive. The environment specification was captured after earlier analyses, and a snapshot repository does not provide a contemporaneous record of every development decision. The protein illustration supplies context for future work only; no structural or mechanistic claim follows from it.
