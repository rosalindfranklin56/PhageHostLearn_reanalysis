# Decision log

Every choice that could change a result, with the date it was made, recorded
before results exist. Feeds report §6 and §7; canvas field 9.

| Date | Step | Decision | Alternatives considered | Reason | Who |
|---|---|---|---|---|---|
| `05.12.2026` | 3 | Columns not used as features: blank cells of the interaction table, `xgb_score` of `RBPbase.csv` | use `xgb_score` as a feature | it is another model's confidence score, computed before deposit; it would mix model output into the inputs | `darynaponomarenko26` |
| `05.12.2026` | 4 | Analysis set = the 10,006 pairs whose strain has K-locus data and whose phage has a genome | keep all 12,970 tested pairs and impute features | a pair with no features on one side cannot be scored at all | `rosalindfranklin56` |
| `05.12.2026` | 4 | Block membership derived from the number of tests per strain (86 = A, 46 = B) | treat the data as one batch | the blocks were deposited merged; the split is clean and recoverable, and block correlates with the positive rate | `rosalindfranklin56` |
| `05.12.2026` | 5 | Capsule type approximated by locus-similarity groups at `<threshold>` | KL-type from Kaptive; assembly-based quality rule | there is no KL-type column and no Kaptive output in the package, so neither is computable here | `rosalindfranklin56` |
| `12.12.2026` | 5 | Row *k* of `all_loci_score_matrix.txt` taken as the *k*-th key of `Locibase.json` | treat the matrix as unusable | confirmed from the authors' code, which indexes both with the same variable | `Yaroslav-2002` |
| `12.12.2026` | 9 | Baselines reported before the model: phage popularity and nearest locus | report the model alone, as the reference study does | the report template requires a baseline first, and without one no gain can be attributed to learning | `Yaroslav-2002` |
| `12.12.2026` | 9 | Splits: grouped by locus, double-blocked by locus and phage, and cross-block A↔B | grouped by locus only | the reference study's own code computes phage groups and never uses them; one phage sits in both parts of every fold | `Yaroslav-2002` |
| `19.12.2026` | 9 | Hit-ratio denominator stated as 131 scorable strains | report over all 200 | 69 strains have no positive and cannot contribute to a hit ratio | `rosalindfranklin56` |
| `19.12.2026` | 9 | Intervals by bootstrap over strains, 2,000 resamples, seed `<n>` | bootstrap over pairs | pairs of one strain are not independent; the unit of inference is the strain | `darynaponomarenko26` |
| `19.12.2026` | 10 | Sensitivity check: repeat every comparison at 100, 95, 90 and 85% identity | leave-one-block-out only | the threshold is the single assumption the proxy rests on | `Yaroslav-2002` |
| `19.12.2026` | 11 | Max pooling over a phage's RBPs rejected | adopt max pooling | tested: ROC AUC 0.783 against 0.780, within noise (`docs/reanalysis_rationale.md` §6) | `darynaponomarenko26` |
| `19.12.2026` | 11 | "The model adds nothing over the baselines" is an acceptable result and will be reported the same way as a positive one | require a positive finding | we have no prior study fixing a minimum gain, so the interval decides | `rosalindfranklin56` |

`<TEAM: fill in the dates and names. A row with no date is worth nothing - the
whole point of this file is that the decision came before the result.>`
