# Data dictionary of the analysis table (Step 9)

One row per column of the table defined in `docs/analysis_plan.md`. Feeds report §7.

| Column | Meaning | Type / unit | Missing code | Allowed values | Source |
|---|---|---|---|---|---|
| `strain` | bacterial strain identifier | text | none | 200 values | row name of `phage_host_interactions.csv` |
| `phage` | phage identifier | text | none | 105 values | column name of `phage_host_interactions.csv` |
| `block` | collection batch | text | none | A, B | derived: 86 tests per strain = A, 46 = B |
| `locus_group` | group of near-identical K-loci at the fixed threshold | integer | none | 1..184 at 100%, 1..92 at 90% | derived from `all_loci_score_matrix.txt` |
| `host_0` .. `host_1279` | ESM-2 vector of the strain's K-locus proteins, averaged | real | none | roughly -1 to 1 | `esm2_embeddings_loci.csv` |
| `phage_0` .. `phage_1279` | ESM-2 vector of the phage's RBPs, averaged | real | none | roughly -1 to 1 | `esm2_embeddings_rbp.csv`, pooled per phage |
| `interaction` | **outcome**: visible spot at a 1:10 phage dilution, read in triplicate | integer | row absent | 0, 1 | `phage_host_interactions.csv` |

## Notes that belong with the table

- **The outcome is binary by construction.** It records initial RBP-receptor
  binding, not productive replication. See `docs/data_generation.md`.
- **A blank cell is not a row.** 15,410 untested pairs are absent from the table
  rather than coded as missing, because the blocked design chose what to test.
- **No column is a date, a plate or a reader.** None of that survived into the
  deposit, so no technical covariate can be modelled.
- `xgb_score` from `RBPbase.csv` is deliberately not a column here; see
  `docs/analysis_plan.md` §2.
