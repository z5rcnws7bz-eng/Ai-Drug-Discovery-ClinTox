# Discussion

> **Author note.** Citation placeholders follow the convention used in `02_methods.md`. They mark
> claims that require a source before submission; the literature matrix in
> `references/` is not yet populated.

---

## 4.1 Principal findings

This study set out to measure how much of the apparent performance of molecular
machine-learning models on the ClinTox CT_TOX endpoint survives chemically
stricter evaluation. Four findings emerged, only one of which concerns model
architecture.

First, **the quality of the benchmark mattered more than the choice of model**.
Every one of the 19 repeated canonical structures in ClinTox carried
contradictory toxicity labels, and curating them changed mean AUPRC by more
than the spread between model families.

Second, **the choice of metric determined whether a generalization gap was
observable at all**. AUROC moved by at most 0.007 between random and
scaffold-separated validation, in one case favouring the harder design, while
AUPRC fell under every architecture.

Third, **stereochemical encoding helped approximately twice as much under
scaffold-separated evaluation** as under random evaluation.

Fourth, **a locked result produced by a single training run did not replicate**,
and the discrepancy traced to compute-backend non-determinism rather than to
anything about the model or the data.

The original research question — whether random splitting produces stronger
apparent performance than scaffold-based evaluation — is answered in the
affirmative, but weakly and only on one metric. The more consequential findings
concern how molecular machine-learning results are measured and reported.

---

## 4.2 Data quality as the dominant lever

That all 19 duplicate groups disagreed with themselves is a property of the
benchmark, not a sampling accident. A structure cannot be both toxic and
non-toxic under a single endpoint definition; these records encode either
label noise or an endpoint whose definition is not fully determined by
structure [citation needed: ClinTox construction; benchmark data quality].

Two consequences follow. The first is practical: removing 2.6% of records
changed measured AUPRC by 0.081, which exceeds the 0.062 spread between the
weakest and strongest classical architecture under the same design. A reader
comparing published ClinTox numbers across papers cannot assume that
differences of this magnitude reflect modelling choices rather than
preprocessing choices. The second is interpretive: because contradictory
duplicates place identical feature vectors in both classes, they impose an
irreducible error floor, and any model that appears to overcome it is
memorising partition assignment rather than chemistry.

A benchmark-faithful dataset was retained precisely so that this effect could
be quantified rather than silently absorbed. The same practice is worth
adopting elsewhere: report the curation decision and its effect size, not only
the final number.

A caveat applies in the opposite direction. Removing contradictory records also
removes genuinely difficult examples, and the curated dataset is therefore
slightly easier by construction. The enrichment ratios reported in Results
section 3.4 are intended to separate that effect from the change in prevalence,
but they do not eliminate it. The honest statement is that curation improved
measured performance and that some part of that improvement is a change in task
difficulty.

---

## 4.3 Why the metric mattered more than the model

AUROC is computed over all decision thresholds and is dominated by the majority
class when prevalence is low. AUPRC conditions on predicted positives and is
therefore far more sensitive to performance on the rare class
[citation needed: AUROC versus AUPRC under class imbalance]. At 6.45%
prevalence, these two metrics answer different questions, and in this study they
disagreed about whether the models generalize.

The practical implication is specific. A paper reporting only AUROC on this
endpoint would have concluded that scaffold separation makes no appreciable
difference — a conclusion that the same experiments contradict when AUPRC is
reported. This is not an argument that AUROC is uninformative; it is an argument
that on rare endpoints it is insufficient on its own, and that the two should be
reported together with prevalence stated.

The effect sizes are small in absolute terms, between 0.015 and 0.040 AUPRC.
No claim is made that scaffold splitting produces a dramatic performance
collapse on this benchmark. The claim is narrower: the gap is consistent in
direction across every architecture tested, and is visible on one metric and
not the other.

---

## 4.4 Stereochemistry and the applicability domain

That chirality-aware fingerprints helped roughly twice as much under
scaffold-separated evaluation is consistent with an applicability-domain
interpretation: when a test molecule has a close analogue in training, coarse
structural features suffice to retrieve the right answer, and finer
stereochemical detail adds little. When the nearest training analogue is more
distant, the model has less to rely on and finer-grained structural information
contributes more.

The similarity analysis supports this reading without establishing it. Random
validation molecules were chemically closer to their training sets than
scaffold-grouped ones (mean maximum Tanimoto 0.504 against 0.447), random
splitting admitted near-identical pairs that scaffold grouping excluded
(maximum 1.000 against 0.879), and within the locked test the compounds the
model missed were less similar to training than those it detected. Three
independent observations point the same way.

They remain correlational. The similarity distributions overlap heavily, the
difference in means is modest, and the error analysis rests on five or six
missed compounds per partition. Chemical familiarity is therefore described
here as a plausible contributor to the random-versus-scaffold gap rather than
as a demonstrated mechanism, and no claim is made to a regulatory-qualified
applicability domain.

---

## 4.5 Development versus locked performance

Development and locked estimates did not diverge in a consistent direction.
XGBoost AUPRC rose on the random partition (0.481 to 0.523) and fell on the
scaffold partition (0.470 to 0.392); the graph model fell on both.

These movements are not interpreted here. With 10 positive molecules per locked
partition, the bootstrap interval on a single AUPRC estimate spans roughly 0.5
in width, which is larger than every development-to-locked change observed.
These shifts are compatible with sampling variation alone, and treating them as
evidence of over- or under-fitting would over-read the data.

What the locked evaluation does support is more modest and more useful: a model
developed under this protocol retained substantial enrichment over the base
rate on data that played no part in its development — 7.58 and 5.64 times
prevalence for XGBoost. That is a statement about the protocol holding up, not
a precise performance estimate.

---

## 4.6 The replication failure and what it implies

The most consequential methodological finding was not planned. The locked graph
network's originally reported performance (random AUPRC 0.064, below
prevalence) proved to be a single non-reproducible run: 21 reruns of the
identical protocol gave a mean of 0.365, with no run falling at or below the
reported value. The cause was non-determinism in the GPU backend, not the
random seed — with the seed held fixed, ten repeats spanned AUPRC 0.070 to
0.592.

Three points deserve emphasis.

**Seeding is not sufficient.** Setting Python, NumPy and PyTorch seeds, and
seeding the data-loader generator, is the standard reproducibility practice and
was followed here. It did not pin the result, because the non-determinism was
below that level. Reporting a seed is therefore not evidence that a result is
reproducible; re-running is.

**A pre-registered protocol does not protect against this.** The locked design
did exactly what it was meant to do — it prevented test-set-informed tuning —
and the result was still wrong. Protocol discipline and numerical
reproducibility are orthogonal guarantees, and the former is often described as
though it implies the latter.

**The failure mode was invisible in the summary statistics.** AUROC 0.449 on
one partition and 0.766 on the other is unusual but not obviously impossible.
The problem became unambiguous only on inspecting the predicted probabilities,
where the model had assigned 0.000 to all ten positives. Saving per-molecule
predictions rather than summary metrics alone is what made the diagnosis
possible, and it is worth adopting as routine.

Had the original number stood, this study would have reported that graph
representations fail to transfer to held-out chemistry while fingerprints
succeed. The corrected analysis supports no such claim: all four paired
comparisons now include zero, and the point estimates favour different models
on different partitions. A plausible, publishable and entirely spurious
architectural conclusion was available, and only replication excluded it.

Deep-model variance on small datasets is recognised in the
literature [citation needed: GNN reproducibility and variance in molecular
property prediction], and that the small-sample regime here — 93 positives in
total — is where it should be expected to matter most.

---

## 4.7 What a model like this could and could not be used for

At the operating threshold examined, the locked XGBoost model achieved
specificity of approximately 0.96 and sensitivity of 0.40 to 0.50. It missed
half of the toxic compounds.

This rules out any use in which a negative prediction is treated as evidence of
safety. It does not rule out use as a ranking or triage aid, where enrichment
of five to eight times the base rate could reduce the number of compounds
requiring early experimental screening, provided that the compounds the model
does not flag are not thereby deprioritised for safety assessment. Brier skill
scores of 0.106 to 0.151 indicate the predicted probabilities carry real but
limited information, and they should be treated as a ranking rather than as
calibrated risks.

These are statements about performance on the ClinTox CT_TOX endpoint. CT_TOX
records clinical trial toxicity outcomes for compounds that reached trials; it
is neither a mechanistic assay nor a general measure of drug safety, and
performance on it does not transfer automatically to any specific toxicity
endpoint of interest.

---

## 4.8 Implications for molecular machine-learning benchmarking

Four recommendations follow directly from these results.

1. **Report AUPRC alongside AUROC, with prevalence stated**, on any endpoint
   with substantial class imbalance. Here, one metric showed a generalization
   gap and the other concealed it.
2. **Report the dataset curation decision and its effect size.** Preprocessing
   moved performance by more than architecture did, and curation choices are
   rarely reported in enough detail to reconstruct.
3. **Report deep-model results as distributions over repeated runs, not as
   single numbers**, and verify on a deterministic backend. A single run is a
   draw from a distribution whose width was, in this study, larger than every
   between-model difference being discussed.
4. **Save per-molecule predictions, not just summary metrics.** The failure here
   was diagnosable only at that level.

The first two concern how results are described; the second two concern whether
they are real.

---

## 4.9 Relation to prior work

Scaffold-based splitting is an established approach to evaluating molecular
models on structurally novel chemistry, and ClinTox is a standard component of
the MoleculeNet benchmark suite [citation needed: MoleculeNet; Bemis-Murcko
scaffolds; scaffold split practice]. This study does not introduce a new method
or a new dataset. Its contribution is a controlled comparison of evaluation
designs on a single endpoint, under a protocol fixed in advance, with
uncertainty and reproducibility reported explicitly.

A systematic comparison against published ClinTox results was deliberately not
attempted. Published numbers vary in dataset version, curation, split
implementation, class-weighting and metric, and the sensitivity analyses here
show that those choices move performance by amounts comparable to the
differences typically being compared. Tabulating such numbers side by side
would imply a comparability that does not exist.

---

## 4.10 Summary

On this benchmark, how performance was measured and how the dataset was curated
affected the reported result more than which model family was used. A
pre-registered locked evaluation confirmed that a fingerprint gradient-boosting
model retains useful enrichment on untouched, scaffold-separated molecules,
while missing half the toxic compounds at the threshold examined. One locked
result did not replicate, and the reason was numerical rather than scientific.
The comparison between fingerprint and graph representations remains open on
these data.
