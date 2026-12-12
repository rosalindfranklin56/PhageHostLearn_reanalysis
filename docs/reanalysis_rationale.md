# Why these changes and not others (appendix to Steps 9 and 10)

This appendix holds the numbers behind each change proposed in
`docs/analysis_plan.md`, so that the changes are conclusions drawn from the data
and not a list of good practice. Sections 7 and 8 of the report take one
sentence each from here.

**Who produced these numbers.** Everything in this file was computed by an AI
agent, not counted by hand by the team. The scripts and their raw output are in
`ai_assisted/`. The team's own hand counts are in `data/checkpoint_table.md` and
`results/funnel.csv`. We keep the two apart on purpose; see the AI declaration in
the top-level README.

## 1. The reproduction is faithful before it is critical

Rebuilt from the deposited files: 274 RBP vectors pooled per phage (105 phages)
joined to 200 pre-pooled host vectors, giving 10,006 pairs x 2,560 features with
333 positives (3.33%) — the paper's own numbers. Grouped 10-fold
cross-validation by locus identity, XGBoost at depth 7, learning rate 0.3, 250
estimators, `scale_pos_weight` set to negatives over positives, as in the code.

| Grouping threshold | Groups | ROC AUC | hit @ 5 | hit @ 10 |
|---|---|---|---|---|
| 100% | 184 | 0.766 | 75.6% | 85.5% |
| 90% | 92 | 0.627 | 51.1% | 59.5% |

The paper reports ROC AUC 65.7% to 81.8% and hit @ 10 of roughly 65% to 84%. We
land inside that range at the top and below it at the bottom, which is expected:
10-fold training sets are smaller than leave-one-group-out ones, and our
single-linkage grouping is stricter than the greedy pass the authors' code uses
(see `docs/upstream_code_findings.md`).

What the reproduction confirms is the paper's own central finding, more starkly:
moving from 100% to 90% locus identity costs 0.14 of ROC AUC and 26 points of
hit @ 10.

## 2. Baselines (the change with the most consequence)

Two baselines on the same splits and the same class weighting.
**Phage popularity**: score a pair by how often that phage was positive in the
training fold — the bacterium is not used at all. **Nearest locus**: copy the
interaction profile of the most similar training strain from
`all_loci_score_matrix.txt`; no machine learning.

| Threshold | Method | ROC AUC | hit @ 5 | hit @ 10 |
|---|---|---|---|---|
| 100% | PhageHostLearn | **0.766** | **75.6%** | **85.5%** |
| 100% | Nearest locus | 0.712 | 70.2% | 74.1% |
| 100% | Phage popularity | 0.664 | 64.1% | 66.4% |
| 90% | PhageHostLearn | **0.627** | 51.1% | 59.5% |
| 90% | Phage popularity | 0.591 | **52.7%** | **60.3%** |
| 90% | Nearest locus | 0.576 | 37.4% | 53.4% |

At 100% identity the model wins clearly: 11.4 points of hit @ 10 over the best
baseline. At 90% it no longer wins on the paper's own headline metric.

**How to state this.** 131 strains are scorable, so one point of hit ratio is
about 1.3 strains and the 0.8-point gap at 90% is a single strain — noise. The
defensible claim is therefore: *at the realistic grouping threshold the system is
statistically indistinguishable from a baseline that never looks at the
bacterium.* That is weaker than "it is worse" and strong enough, because the
study's thesis is specificity at the level of the strain.

Note also that the lower end of the paper's reported range (hit @ 10 near 65%) is
reached by the popularity baseline at 100% identity (66.4%). The bottom of the
published range does not require a model.

## 3. Validation across collections

The data are two batches (`results/confounding_tables.md`). Training on one and
testing on the other is the strongest external test the files allow, and the
paper does not report it.

| Train → test | ROC AUC | hit @ 5 | hit @ 10 |
|---|---|---|---|
| A → B | 0.597 | 34.7% | 50.7% |
| B → A | 0.583 | 44.6% | 62.5% |
| Grouped CV at 100% (for comparison) | 0.766 | 75.6% | 85.5% |

Changing collection costs more than removing locus relatives: 0.58 to 0.60 is
below even the 90% threshold result. The paper's in vitro validation does not
cover this, because it uses a different label (spot test on 28 isolates) and only
59 phages.

## 4. What the ranking is actually driven by

Correlation between a phage's mean predicted score and that phage's overall
spot-test positive rate, and the same quantity per strain:

| | Threshold 100% | Threshold 90% |
|---|---|---|
| Phage side | **0.924** | **0.932** |
| Strain side | 0.268 | 0.186 |

The score is almost a function of which phage it is. This is the mechanism behind
section 2: the popularity baseline matches the model because the model is close
to being that baseline.

The same thing appears in the in vitro predictions. Running the authors' own
trained model over the 30 isolates of `Locibase_invitro.json` against all 105
phages, the four phages that appear most often in the top-five lists are
K65PH164 (30 of 30 isolates), K7PH164C4 (16), K30lambda2 (14) and K2064PH2 (8) —
exactly the four the paper names, and K65PH164 is recommended to every isolate
without exception. Across all top-five lists we count 23 unique phages; the
paper reports 17 across its 28 isolates.

The paper observes this and accepts it: it states that the top candidates often
have a broad host range and are not K-locus specific. It does not treat the
observation as a threat to its own claim of strain-level specificity. The gap
between that observation and that conclusion is the core of our re-analysis.

## 5. Precision and recall, which the paper does not report

Out-of-fold predictions at the operating point the tool would actually be used
at: the top five phages per strain go to the laboratory.

| | Threshold 100% | Threshold 90% |
|---|---|---|
| Confirmed (TP) | 169 | 113 |
| Not confirmed (FP) | 831 | 887 |
| Interactions missed (FN) | 164 | 220 |
| Precision | 16.9% | 11.3% |
| Recall | 50.8% | 33.9% |
| Median rank of the first true hit | 1 | 4 |
| Worst rank of the first true hit | 59 | 56 |
| Strains with no hit in the top 10 | 19 of 131 | 53 of 131 |

The same predictions give hit @ 10 of 85.5% and a precision of 16.9%: hit ratio
asks whether at least one of ten is real, precision asks how many of five are.
The authors argue, reasonably, that in a clinical setting a missed working phage
costs more than a wasted test. That makes recall the number to report — and it is
50.8% at best and 33.9% at the realistic threshold.

## 6. One change we tested and rejected

Max-pooling instead of mean-pooling over a phage's RBPs, which the deposited
per-protein vectors make free to try: ROC AUC 0.783 against 0.780, hit @ 10
83.2% against 81.7% (unweighted runs, threshold 100%). Within noise.
Phage-side aggregation is not the bottleneck, so we drop this lever with numbers
rather than on judgement.

## 7. What we did not test, and the cost of testing it

- **Host-side aggregation.** Averaging about 19 proteins into one vector erases
  gene order and capsule composition. This is the likeliest real bottleneck, and
  it cannot be changed from the deposit: it needs ESM-2 re-run over 3,880
  proteins, the only step here that wants a GPU.
- **Defence systems as features.** The authors found 43 systems in the clinical
  isolates and say themselves that such systems belong in the model.
  DefenseFinder is cheap; the genomes are in the Zenodo archive.
- **O-locus.** An alternative receptor, not modelled at all, so pairs that do not
  act through the K-antigen are missed by construction.
- **Swapping ESM-2 or tuning XGBoost.** Not proposed. The gap between 0.77 and
  0.58 is produced by the splits and the label, not by the architecture, and
  tuning on these splits would move the leakage into the hyperparameters.
