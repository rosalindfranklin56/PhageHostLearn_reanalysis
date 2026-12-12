# Quality rule (Step 5)

**Rule fixed on `<DATE>`, before any result was looked at.** Feeds report §6;
canvas fields 8 and 9. `<TEAM: the date is the point of this file. Fill it in and
do not change it afterwards.>`

## 1. The constraint that shapes this rule

A quality rule only means something if it can be computed from the files we have.
This package has **no strain-to-KL-type column** and **no Kaptive output**, so
rules based on typing confidence or assembly fragmentation cannot be applied
here, however sensible they sound. `docs/upstream_code_findings.md` shows why:
`serotypesValencia.csv` and the raw Kaptive files exist in the authors' working
folder and were never deposited.

## 2. What we can compute

| Quantity | Source | Available |
|---|---|---|
| number of K-locus proteins per strain | `Locibase.json` | yes: 3,880 proteins over 200 strains, mean 19.4, range 10-25 |
| locus similarity between strains | `all_loci_score_matrix.txt` | yes: 200 x 200, unlabelled |
| number of predicted RBPs per phage | `RBPbase.csv` | yes: 274 over 105 phages |
| number of tests per strain | `phage_host_interactions.csv` | yes: 86 (block A) or 46 (block B) |
| KL-type of a strain | — | **no** |
| Kaptive confidence | — | **no** |
| assembly contiguity of a bacterial genome | genome archive | only if the archive is downloaded |

## 3. The locus-group proxy

Strains are grouped by locus similarity above a threshold, as a **proxy** for
capsule type. The row order of the unlabelled matrix is the key order of
`Locibase.json`, confirmed from the authors' code.

| Threshold | Groups | Groups of one strain |
|---|---|---|
| 100% | 184 | 175 |
| 95% | 110 | 71 |
| 90% | 92 | 57 |
| 85% | 87 | 53 |

The paper counts 89 KL-types with 45 singletons. The 90% threshold gives 92
groups with 57 singletons, which is the closest match and is the evidence that
the proxy is usable. `<TEAM: say in one sentence which threshold you fix and
why.>`

## 4. The tiers

`<TEAM: fill this in. Each rule must be computable from section 2, and each tier
needs a count. A worked shape:

| Tier | When | Count | In the primary analysis? |
|---|---|---|---|
| Bronze | ... | ... | no |
| Silver | ... | ... | yes |
| Gold | everything else | ... | yes |

Then: which tiers form the primary analysis, and which sensitivity analysis tests
that choice. Record the decision in docs/decision_log.md with today's date.>`

## 5. Units that cannot be scored at all

Independent of any tier: **69 of the 200 strains and 12 of the 105 phages have no
positive** after the join. They cannot appear in a hit ratio. This is not a
quality problem but it fixes the denominator of every ranking metric at 131
strains.
