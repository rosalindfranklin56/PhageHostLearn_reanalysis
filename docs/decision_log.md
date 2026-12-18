# Decision log

Every choice that could change a result, with the date it was made. The
**Before results?** column says whether the decision was fixed in advance or
taken after the corresponding number had been seen. Feeds report §6 and §7;
canvas field 9.

Dates are ISO 8601. People: [@Yaroslav-2002](https://github.com/Yaroslav-2002),
[@rosalindfranklin56](https://github.com/rosalindfranklin56),
[@darynaponomarenko26](https://github.com/darynaponomarenko26).

| Date | Step | Decision | Alternatives considered | Reason | Before results? | Who |
|---|---|---|---|---|---|---|
| 2026-12-05 | 3 | Columns not used as features: blank cells of the interaction table, `xgb_score` of `RBPbase.csv` | use `xgb_score` as a feature | it is another model's confidence score, computed before deposit; it would mix model output into the inputs | yes | darynaponomarenko26 |
| 2026-12-05 | 4 | Blank cells excluded, never read as `0` | treat blanks as negatives | a blank means "not tested"; the blocked design chose what was tested, so blanks are missing not at random | yes | darynaponomarenko26 |
| 2026-12-05 | 4 | Analysis set = the 10,006 pairs whose strain has K-locus data and whose phage has a genome | keep all 12,970 tested pairs and impute features | a pair with no features on one side cannot be scored at all | yes | rosalindfranklin56 |
| 2026-12-05 | 4 | Block membership derived from the number of tests per strain (86 = A, 46 = B) | treat the data as one batch | the blocks were deposited merged; the split is clean and recoverable, and block correlates with the positive rate | yes | rosalindfranklin56 |
| 2026-12-05 | 5 | Quality rule grades strains by Kaptive typing confidence | locus-similarity grouping | typing confidence is the most direct proxy for capsule type | yes | rosalindfranklin56 |
| 2026-12-12 | 5 | **Withdrawn.** The package contains no Kaptive output, so the rule above can never be computed. Replaced by locus-similarity grouping | keep the rule and mark it unverifiable | raised by instructor feedback; a rule that cannot be computed from the files we hold is not a rule | yes | rosalindfranklin56 |
| 2026-12-12 | 5 | Row *k* of `all_loci_score_matrix.txt` taken as the *k*-th key of `Locibase.json` | treat the matrix as unusable | confirmed from the authors' code, which indexes both with the same variable | yes | Yaroslav-2002 |
| 2026-12-12 | 5 | 90% fixed as the primary similarity threshold | 100%, as in the paper's headline setting | at 90% the proxy gives 92 groups against the paper's 89 capsule types; 100% leaves near-identical loci in training | yes | Yaroslav-2002 |
| 2026-12-12 | 9 | Baselines reported before the model: phage popularity and nearest locus | report the model alone, as the reference study does | the report template requires a baseline first, and without one no gain can be attributed to learning | yes | Yaroslav-2002 |
| 2026-12-12 | 9 | Splits: grouped by locus, double-blocked by locus and phage, and cross-block A↔B | grouped by locus only | the reference study's own code computes phage groups and never uses them; one phage sits in both parts of every fold | yes | Yaroslav-2002 |
| 2026-12-12 | 9 | Single-linkage grouping of the similarity matrix | the authors' one-pass greedy grouping | single linkage is the strictest option, so our numbers err low rather than high | yes | Yaroslav-2002 |
| 2026-12-12 | 9 | Grouped 10-fold cross-validation instead of true leave-one-group-out | run full leave-one-group-out | one model fit takes about 30 s, so LOGOCV over 184 groups would take ~1.6 h per threshold; 10-fold keeps the no-relatives rule and is slightly conservative | no — practical constraint, see note 2 | darynaponomarenko26 |
| 2026-12-12 | 9 | Model reproduction kept in `ai_assisted/` and declared; every checkpoint number counted by hand | fold the reproduction into the main results | the course requires the data work to be done in a spreadsheet, and mixing the two would misrepresent who computed what | yes | rosalindfranklin56 |
| 2026-12-19 | 9 | Hit-ratio denominator stated as 131 scorable strains | report over all 200 | 69 strains have no positive and cannot contribute to a hit ratio | no — reporting choice, see note 2 | rosalindfranklin56 |
| 2026-12-19 | 9 | Intervals by bootstrap over strains, 2,000 resamples, seed `42` | bootstrap over pairs | pairs of one strain are not independent; the unit of inference is the strain | no — see note 2 | darynaponomarenko26 |
| 2026-12-19 | 10 | Sensitivity check: repeat every comparison at 100, 95, 90 and 85% identity | leave-one-block-out only | the threshold is the single assumption the proxy rests on | yes | Yaroslav-2002 |
| 2026-12-19 | 11 | Max pooling over a phage's RBPs rejected | adopt max pooling | tested: ROC AUC 0.783 against 0.780, within noise (`docs/reanalysis_rationale.md` §6) | no — decided from the test itself | darynaponomarenko26 |
| 2026-12-19 | 11 | "The model adds nothing over the baselines" is an acceptable result and will be reported the same way as a positive one | require a positive finding | we have no prior study fixing a minimum gain, so the interval decides | no — see note 3 | rosalindfranklin56 |

## Notes

**1. One decision was withdrawn, and both rows are kept.** The quality rule of
2026-12-05 rested on Kaptive typing confidence, which this package does not
contain, so it could never have been applied. We keep the original row rather
than deleting it, because a log that shows no reversed decisions is not a record
of how the work actually went.

**2. Four decisions were made after a number had been seen.** We mark them rather
than back-dating them. The 10-fold deviation and the 131 denominator are not
choices that could flatter a result — the first makes our numbers lower, the
second makes the denominator smaller and therefore harder on us. The bootstrap
unit was settled once the first intervals were computed and applies to every
number we report.

**3. The null-result commitment was agreed in discussion before the first run and
written down on 2026-12-19.** We record the date it was written, not the date it
was agreed, because only the written date can be checked. Readers should weigh
it accordingly: it is a statement of intent, not a pre-registration.

**4. The sequence is not tidy, on purpose.** The quality rule was fixed on
2026-12-05, but the matrix row order it depends on was only confirmed on
2026-12-12. For that week the rule rested on an unverified assumption, and the
log shows it.
