# Analysis plan (Step 9)

Feeds report §7. **Nothing here was run as part of the required work.** The
numbers that justify the choices are in `docs/reanalysis_rationale.md`.

## 1. The analysis table

One row per **strain x phage pair** that was tested: 10,006 rows.

| Column | Meaning | Source |
|---|---|---|
| `strain` | strain identifier | `phage_host_interactions.csv`, row name |
| `phage` | phage identifier | `phage_host_interactions.csv`, column name |
| `block` | A or B, from the number of tests per strain | derived |
| `locus_group` | group id at the chosen similarity threshold | `all_loci_score_matrix.txt` |
| host features | 1,280 numbers, one vector per strain | `esm2_embeddings_loci.csv` |
| phage features | 1,280 numbers, pooled over that phage's RBPs | `esm2_embeddings_rbp.csv` |
| `interaction` | **outcome**: 1 = visible spot at 1:10 dilution, 0 = none | `phage_host_interactions.csv` |

The unit of observation is the pair. The **unit of inference is the strain**,
because the question is "which phage for this strain", so every interval and
every resampling works over strains.

## 2. Columns that must not be used

| Not used | Why |
|---|---|
| blank cells of the interaction table | not a measurement; blank is not a zero |
| `xgb_score` in `RBPbase.csv` | the RBP detector's own confidence, computed before deposit; using it would mix a model's output into the features |
| anything derived from the outcome | leakage |
| `block` as a predictor | it encodes the laboratory run, not biology; it is used only to form splits |

## 3. The baseline first, then the model

Required by the report template, and absent from the reference study.

1. **Phage popularity.** Score a pair by that phage's positive rate in the
   training part. The bacterium is not used. This is the floor any
   strain-specific claim must clear.
2. **Nearest locus.** Copy the interaction profile of the most similar training
   strain. No machine learning, but it does use the bacterium.
3. **PhageHostLearn as published.** ESM-2 features, XGBoost at depth 7, learning
   rate 0.3, 250 estimators, `scale_pos_weight` = negatives / positives.

A claim of strain-level specificity requires the model to beat **both**
baselines, not only the popularity one.

## 4. Validation: what stays together in a split

| Split | What it answers | Kept together |
|---|---|---|
| Grouped by locus group | a strain with no close relative in training | all strains of a locus group |
| **Double-blocked** | a new strain *and* an unseen phage | locus group **and** phage |
| **Train on A, test on B, and the reverse** | another collection | the whole block |

The reference study groups only by locus; `groups_phage` exists in its code and
is never passed to the splitter. The double-blocked split and the cross-block
test are our two additions.

Grouping thresholds reported: 100%, 95%, 90%, 85%. The headline number is the
cross-block result, not the 100% one.

Anything learned from data happens inside the training part only: locus
grouping is fixed in advance from sequence similarity and never uses the
outcome.

## 5. The measure and its interval

- **ROC AUC** over all out-of-fold predictions: the chance that a positive pair
  scores above a negative one.
- **Hit ratio at k** (k = 1, 5, 10, 20): the share of strains with at least one
  true positive in the top k. **Denominator 131, not 200**: 69 strains have no
  positive at all and cannot be scored. This must be stated wherever the number
  appears.
- **Precision and recall at the top-5 operating point**, because that is how the
  tool would be used. Neither appears in the reference study.
- **Interval:** bootstrap over **strains**, 2,000 resamples, seed fixed and
  recorded. Resampling pairs instead of strains would understate the interval,
  since pairs of one strain are not independent.

**Is there enough?** 333 positives over 10,006 pairs (3.33%) and 131 scorable
strains. One point of hit ratio is about 1.3 strains, so differences under about
3 points cannot be called.

## 6. Empty results tables and figures

In `results/empty_tables.md`.

## 7. The sensitivity check

**Threshold sensitivity of the locus-group proxy.** Repeat the whole comparison
at 100%, 95%, 90% and 85% identity. If the ordering of model and baselines
changes with the threshold, the conclusion belongs to the threshold and not to
the method. This is the check we report; `docs/reanalysis_rationale.md` section 2
already shows the ordering does change between 100% and 90%.

`<TEAM: if you want a second check, the natural one is leaving block B's unique
phages out of block A's training set. Write it here or delete this note.>`
