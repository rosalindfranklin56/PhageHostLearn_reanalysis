# What the authors' code shows (Steps 3 and 6)

Source: [github.com/dimiboeckaerts/PhageHostLearn](https://github.com/dimiboeckaerts/PhageHostLearn),
archived at DOI 10.5281/zenodo.11074747. 55 files. The repository holds **no data**:
only code, HMM profiles and one trained model, `code/phagehostlearn_esm2_xgb.json`.
We read the code and inspected that model; we did not re-run the pipeline.

Report §6 (sources, FAIR). Every claim below names the file it comes from.

## 1. What the code settles

**Row order of the similarity matrix.** `all_loci_score_matrix.txt` carries no row
or column labels. In `phagehostlearn_features.py` a strain's group is recorded as
the index `i` in the order of `loci_embeddings['accession']`, and in
`logocv_results.py` that same `i` indexes `matrix[i,:]`. So row *k* of the matrix
is the *k*-th key of `Locibase.json`. This turns our Step 4 assumption into a
documented fact.

**Our join reproduces the published training set exactly.** The deposited trained
model stores `scale_pos_weight = 29.048048`. The code sets that parameter to
negatives divided by positives. 9,673 / 333 = 29.048048. Our hand-counted
10,006 pairs and 333 positives are therefore the authors' own numbers, to six
decimal places.

**Feature order is host first, then phage.** Feeding our 10,006 x 2,560 matrix to
the authors' trained model gives an in-sample ROC AUC of 1.0000 in the order
[host | phage] and 0.5417 in the order [phage | host]. For a model trained from
scratch this is only a column permutation, but it also shows the deposited model
separates its own training data perfectly: it is heavily overfitted and is usable
for predicting new cases, not for judging performance.

**Pooling.** `compute_esm2_embeddings_loci` averages over a strain's K-locus
proteins before saving, so `esm2_embeddings_loci.csv` is already one vector per
strain. `esm2_embeddings_rbp.csv` is one vector per protein. Phage-side
aggregation can therefore be changed from the deposited files; host-side cannot,
without re-running ESM-2 on all 3,880 proteins.

**The grouping is not single linkage.** `logocv_results.py` makes one greedy pass:
for row *i* it takes every *j* with similarity at or above the threshold, and if
*i* has no group yet the whole set receives one. That is more permissive than
single-linkage clustering, so it produces more groups and a weaker separation
between training and test parts.

## 2. What is wrong in the code

**`logocv_results.py` cannot run past its first threshold.** The inner
`for i in range(matrix.shape[0])` overwrites the `i` of the outer loop over
thresholds. After it `i = 199`, and the next statement indexes `tstr[i]` in a
list of 10 elements. We reproduced the loop structure in isolation: the second
iteration raises `IndexError: list index out of range`. This is the script that
produces the published cross-validation curves.

**Grouping by phage is computed and then unused.** `construct_feature_matrices`
returns `groups_phage`, but the cross-validation loop in
`phagehostlearn_training.ipynb` passes only `groups_loci`. One phage occurs in up
to 200 pairs, so its RBP vectors sit in the training and the test part of every
fold.

## 3. Files the code needs that were never deposited

| File named in the code | What it is | Consequence for us |
|---|---|---|
| `serotypesValencia.csv` | serotype (KL-type) per strain | this is why the package has no KL-type column |
| `klebsiella_phage_host_interactions.xlsx` | block A on its own | only the merged CSV was deposited |
| `klebsiella_interactions_part2.xlsx` | block B on its own | the block structure must be recovered by counting tests per strain |
| `kaptive_results.json`, `kaptive_results_all_loci.fasta` | raw Kaptive output | typing calls and confidence levels cannot be checked |

This is a specific, nameable gap in the deposit rather than a general complaint
that data are missing, and it is the evidence for our FAIR assessment.

## 4. Smaller discrepancies in the deposited files

- `Locibase_invitro.json` holds **30** entries; the paper describes 28 clinical
  isolates.
- The bacterial genome archive contains incomplete BLAST artefacts from
  `makeblastdb` (`.ndb`, `.not`, `.ntf`, `.nto` present; `.nhr`, `.nin`, `.nsq`
  absent, so the database cannot be used) and a `.DS_Store` file.
- Every phage FASTA is written as one unwrapped line, so the files passed through
  an undocumented post-processing script.
- The phage genome we inspected (S13d, 46,281 bp) has no terminal repeats: its
  ends are unresolved, and nothing in the deposit says so.
