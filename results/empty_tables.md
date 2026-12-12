# Empty results tables and figures (Step 10)

Headers and row labels, no numbers. Feeds report §7.

## Table 1. Baselines and model, by grouping threshold

Hit ratio denominator: **131 strains** (69 of the 200 have no positive).

| Threshold | Method | ROC AUC (95% CI) | hit @ 1 | hit @ 5 | hit @ 10 | Precision @ 5 | Recall @ 5 |
|---|---|---|---|---|---|---|---|
| 100% | Phage popularity | | | | | | |
| 100% | Nearest locus | | | | | | |
| 100% | PhageHostLearn | | | | | | |
| 95% | Phage popularity | | | | | | |
| 95% | Nearest locus | | | | | | |
| 95% | PhageHostLearn | | | | | | |
| 90% | Phage popularity | | | | | | |
| 90% | Nearest locus | | | | | | |
| 90% | PhageHostLearn | | | | | | |
| 85% | Phage popularity | | | | | | |
| 85% | Nearest locus | | | | | | |
| 85% | PhageHostLearn | | | | | | |

## Table 2. Split designs compared, at a fixed threshold

| Split | Groups held together | ROC AUC (95% CI) | hit @ 10 (95% CI) |
|---|---|---|---|
| Grouped by locus only (as published) | locus group | | |
| Double-blocked | locus group and phage | | |
| Train A, test B | whole block | | |
| Train B, test A | whole block | | |

## Table 3. Errors at the top-5 operating point

| Threshold | TP | FP | FN | Precision | Recall | Median rank of first hit | Strains with no hit in top 10 |
|---|---|---|---|---|---|---|---|
| 100% | | | | | | | |
| 90% | | | | | | | |

## Table 4. What the ranking depends on

| Threshold | corr(mean score per phage, that phage's positive rate) | corr(mean score per strain, that strain's positive rate) |
|---|---|---|
| 100% | | |
| 90% | | |

## Figures

1. **The pipeline**, one box per step, raw files to analysis table (report §5).
2. **The funnel**, pairs and positives at each step, from `results/funnel.csv`.
3. **Hit ratio against k**, one line per method, one panel per threshold. This is
   the figure that shows whether the model beats the baselines.
4. **ROC curves** for model and baselines at 100% and at 90%, two panels.
5. **Positive rate by block**, bar chart, with the lost strains and phages marked.

## The sensitivity check

Table 1 is itself the check: it repeats every comparison at four thresholds. We
report whether the ordering of methods is stable. Reading rule fixed in advance:
if the ordering changes between thresholds, the conclusion belongs to the
threshold, not to the method.
