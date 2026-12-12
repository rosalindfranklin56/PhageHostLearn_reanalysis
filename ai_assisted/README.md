# AI-assisted work (not part of the required hand-count)

**Read this before using anything in this folder.**

The project rule is that all data work is done in a spreadsheet, without code.
Every number the project asks us to produce was counted that way by the team, and
lives in `data/checkpoint_table.md` and `results/funnel.csv`.

The files here are different. They were written and run by an AI agent (Claude)
to reproduce the reference study's model and to test the changes we propose. We
did not write this code and we did not run it by hand. It is included because the
numbers in `docs/reanalysis_rationale.md` come from it and must be checkable, not
because it is our own work. The top-level README declares this.

## What is here

| File | What it does |
|---|---|
| `cv_pw.py` | rebuilds the 10,006 x 2,560 feature matrix from the deposited embeddings and runs grouped 10-fold cross-validation at two thresholds |
| `base.py` | the two baselines (phage popularity, nearest locus) on the same splits |
| `invitro.py` | loads the authors' own trained model and ranks all 105 phages for the 30 isolates of `Locibase_invitro.json` |
| `errs.py` | out-of-fold predictions against the spot tests: TP, FP, FN, rank of the first hit, and what the score correlates with |
| `cv_pw_results.json`, `baseline_results.json`, `invitro_top5.json`, `maxpool_results.json` | the raw output the rationale quotes |

## What it needs to run

Python with `numpy`, `xgboost` and `scikit-learn`; the four Zenodo embedding
files and `all_loci_score_matrix.txt`; and, for `invitro.py`, the authors'
`phagehostlearn_esm2_xgb.json` from their GitHub repository. The paths at the top
of each script point at a local download and must be edited.

## Known deviations from the published method

- **Grouped 10-fold instead of leave-one-group-out.** One model fit takes about
  30 seconds, so true leave-one-group-out over 184 groups would take about 1.6
  hours per threshold. The 10-fold version keeps the rule that no relatives cross
  the split and trains on slightly less data, so its numbers are a little
  conservative.
- **Single-linkage grouping instead of the authors' greedy pass.** Stricter, so
  it yields fewer and larger groups. See `docs/upstream_code_findings.md`.
