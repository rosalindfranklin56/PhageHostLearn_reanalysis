# Does the model know the bacterium? A design audit of strain-level phage–host prediction

**BI27 · Experimental Design and Data Reproducibility · Project 2 · Group 2**

[@Yaroslav-2002](https://github.com/Yaroslav-2002) · [@rosalindfranklin56](https://github.com/rosalindfranklin56) · [@darynaponomarenko26](https://github.com/darynaponomarenko26) · [PhageHostLearn_reanalysis](https://github.com/rosalindfranklin56/PhageHostLearn_reanalysis), tag `report-v1` · 2026-12-19

## 1. Summary

Phage therapy needs a way to pick, from a bank of phages, the few worth testing against a patient's isolate. Boeckaerts et al. (2024) built PhageHostLearn, which embeds phage receptor-binding proteins and bacterial capsule-locus proteins with a protein language model and ranks phages for a strain. We do not build a model: we audit that design and specify a re-analysis. The data are 215 *Klebsiella* strains × 132 phages of spot tests, which our hand audit reduced to 10,006 scorable pairs with 333 confirmed interactions — the figures the paper reports. The audit found two undeclared features: 54% of the matrix was never tested, and the experiment is two collection batches whose positive rates differ twofold, with every unit lost at the join belonging to one of them. Our plan adds what the reference study omits: baselines, a split holding back the phage as well as the strain, and a test across collections. The hard limit is the outcome, which records attachment rather than killing.

## 2. Question and reference study

**Question.** Does a phage–host model's ranking depend on *which bacterium* it is, or mostly on *which phage* it is? Objective type: **predictive, evaluated critically**.

**Reference study.** Boeckaerts et al., *Nature Communications* 15:4355 (2024), asked whether phage–host specificity is predictable at strain level rather than species level. Interaction was measured by spot test, a pair called positive when a visible clearing appeared at a 1:10 phage dilution, read in triplicate. Phage genes were called with PHANOTATE and receptor-binding proteins found with PhageRBPdetect; capsule loci were typed with Kaptive. Every protein was embedded with ESM-2, phage vectors averaged per phage and host vectors per strain, then concatenated into 2,560 numbers per pair, which XGBoost scores and ranks. Validation was leave-one-group-out cross-validation grouped by capsule-locus identity, reported as ROC AUC and hit ratio at *k*, plus laboratory validation on 28 clinical isolates. They concluded the system can shortlist candidates, while noting performance falls as near-identical loci leave the training set.

**What we take and change.** We take the question, data and biology unchanged, including the authors' own finding about that drop. We change the evaluation: answering our question needs a **baseline**, a split holding back the **phage**, and a test on a **second collection** — none of which the study reports. We exclude feature-importance ranking: what a tree ensemble leans on is a hypothesis about the model, not evidence about biology.

## 3. Study design

**Units.** Observational unit: one strain × phage pair. Unit of inference: **the strain**, since the question is "which phage for this strain". Counts: 215 strains × 132 phages = 28,380 cells; 12,970 tested; 10,006 with features on both sides; 333 positives (3.33%); 131 strains scorable.

**Comparison.** Three methods on identical splits: phage-popularity baseline, nearest-locus baseline, PhageHostLearn as published. Nothing was assigned. Design type: **observational with found blocks**.

**Confounding.** Counting non-blank cells per strain splits the collection cleanly, with nothing in between:

| | Strains | Phages | Pairs | Positives | Positive rate |
|:--|--:|--:|--:|--:|--:|
| Block A | 62 | 59 | 3,658 | 180 | 4.92% |
| Block B | 138 | 46 | 6,348 | 153 | 2.41% |

Block, strain set, phage set and laboratory run travel together, and so does the positive rate. Loss is uneven too: all 15 strains and all 27 phages dropped at the join are in block A. Nothing in the files names the block; we recovered it by counting. Because the candidate causes are inseparable, these data can show *whether* performance survives a change of collection but never *why* it does not, so block is used only to form a split, never as a predictor.

**Clustering.** Strains with near-identical loci must stay together in a split, or a near-twin leaks the answer. One phage occurs in up to 200 pairs, so a phage must stay together too.

**The missing experiment.** A prospective, balanced cross-collection test: 60 isolates from two hospitals and 20 phages from an unused bank, every pair tested, so missingness is zero by design. Every plate carries a propagation-host positive and a sterile-medium negative, separating infection from lysis from without. Triplicate at 1:10 and 1:10³, the second dilution recorded rather than collapsed. Plate position and reading order randomised, plates read blind to the prediction.

## 4. Data generation: what is measured, and how

| | Phenotype layer | Genome layer |
|:--|:--|:--|
| **Material** | *K. pneumoniae* isolates and lytic phages, Valencia collections, from frozen stock | the same isolates and phages |
| **Technology, library, depth** | — | short reads; platform, read type, length, library and depth all **not stated**; only assemblies are deposited |
| **Why this technology** | — | assemblies suffice for a capsule locus and phage genes, but short reads break at repeats and a fragmented assembly can split the K-locus |
| **Phenotype assay** | spot test, visible clearing at **1:10**, in **triplicate** | — |
| **Files obtained** | interaction matrix, CSV, 70 kB | 105 phage FASTA (1.8 MB), 200 genome FASTA (342 MB), derived files (11 MB) |
| **Public data** | assay, dilution, replication stated; replicate-level results, plate, date, reader, MOI **not stated** | assembler, platform, depth and Kaptive database version **not stated** |

**Is this adequate?** For ranking which phage binds a strain, yes: the assay measures the event the model is built on. For anything therapeutic, no. The authors state a visible spot reflects the initial receptor interaction and **not necessarily productive replication**; lysis from without clears a plate without killing. Their own validation shows the gap: 33 interactions confirmed at 1:10, only 16 of those also at 1:10³.

**What we would do differently.** Record both dilutions as an ordinal outcome instead of collapsing to binary; add a growth-inhibition readout over at least 16 hours so attachment and killing are separable; test a full grid; keep plate, date, reader and replicate identity so technical variation can be modelled.

## 5. Processing pipeline: from raw files to an analysis table

```
phage FASTA --[1] PHANOTATE --> genes --[2] PhageRBPdetect --> RBPs --[3] ESM-2 --> vectors
                                                                                      |
                                                                           [7] mean-pool per phage
                                                                                      |
genome FASTA --[4] Kaptive --> K-locus --[5] Locibase --[6] ESM-2 --> vectors         |
                                                                |                     |
                                                   [8] mean-pool per strain           |
                                                                \____ [9] concat ____/
                                                                      2,560 numbers
                                                                            |
                                            [10] JOIN with spot tests -> 10,006 rows
```

| Step | Tool, version | What you check, and why it matters | Pass rule, fixed in advance |
|:--|:--|:--|:--|
| 1–2 Gene calling, RBP detection | PHANOTATE 1.5.0; PhageRBPdetect 2.1.3 | RBPs per phage — a model inside the pipeline, so its errors enter the features | 105 genomes, md5 matches; 274 rows over 105 phages; its own score never a feature |
| 3, 6 Embedding | ESM-2 1.0.3 `t33_650M_UR50D` | row keys match the source file | 274 × 1,280 phage side; 200 × 1,280 host side |
| 4 Capsule typing | Kaptive 2.0.0 | missing genes are replaced by reference genes, so some "observed" proteins are references | **not checkable**: typing output never deposited |
| 5 Locus proteins | — | proteins per strain, the host features; the quality tier is assigned here | 200 entries, 3,880 proteins, mean 19.4, range 10–25 |
| 7–8 Pooling | — | host vectors arrive **already averaged**, so host pooling cannot change without re-running ESM-2 on 3,880 proteins | row order equals key order of `Locibase.json` |
| 9–10 Concatenate and join | spreadsheet (ours) | where units are lost, and by which cause | 2,560 columns; 10,006 pairs and 333 positives |

Steps 1–9 were run by the authors before the data reached us, so our pass rules there check the deposited files rather than re-run them; a difference would be reported and the deposited file would stay the input.

**How we would run it, and how versions are recorded.** Through a workflow manager — nf-core/bacass for bacterial assemblies, phage-assembly-nf for phages — not step by step and not in Galaxy: these are a few steps repeated over 305 genomes, so a manager resumes without redoing finished work, records what ran, and moves to another machine unchanged, which the cross-team rerun requires. Galaxy ties its history to one instance; step-by-step execution is the only option where capturing a version depends on someone remembering. A container and the pipeline's version report do different jobs: the image or lock file, digest recorded, defines what *can* run; `software_versions.yml` records what *did* run. We would also record the **Kaptive database version**, since a typing call depends on the database and not only the tool, plus every seed. Units are lost at step 10 and only there; units lost upstream, before deposit, are visible to us only as absences.

## 6. Data sources, quality and FAIR

| Source | Identifier, version | Freeze date | Licence | Level |
|:--|:--|:--|:--|:--|
| Interaction matrix, proteins, embeddings, genomes | Zenodo 10.5281/zenodo.11061100, v2 | 2026-12-05 | CC BY 4.0 | processed, derived |
| Reference implementation | github.com/dimiboeckaerts/PhageHostLearn, 10.5281/zenodo.11074747 | 2026-12-12 | per repository | code |

**Quality rule, committed 2026-12-12, before any result.** The package has no capsule-type column and no typing output, so a rule based on typing confidence could never be applied. Strains are grouped by capsule-locus similarity above a threshold as a stated proxy for type; **90% is primary**.

| Threshold | 100% | 95% | **90%** | 85% | *Paper* |
|:--|--:|--:|--:|--:|--:|
| Groups | 184 | 110 | **92** | 87 | *89 types* |
| Single-strain groups | 175 | 71 | **57** | 53 | *45 singletons* |

At 90% the proxy gives 92 groups against the paper's 89 types; that agreement is the evidence it is usable. It rests on the row order of an unlabelled matrix, which we confirmed from the authors' code rather than assumed.

**The funnel.**

| Step | Pairs | Positives | Who was lost |
|:--|--:|--:|:--|
| Cells in the matrix | 28,380 | 465 | — |
| Keep pairs actually tested | 12,970 | 465 | 15,410 never tested; the blocked design chose which |
| Join on available features | **10,006** | **333** | 2,964 pairs, 132 positives: 885/61 strain has no K-locus data (15 strains), 1,674/60 phage has no genome (27 phages), 405/11 both — all in block A |

**The data audit.** Every guide checkpoint matched: 215 strains, 132 phages, 28,380 cells, 465 positives, 12,505 negatives, 15,410 blanks, 12,970 tested, 200 and 105 with features, 10,006 pairs, 333 positives, 3.33%. Nothing failed. Two counts are our own additions with no guide value: 3,880 K-locus proteins, 274 RBP rows. One trap is recorded for the next team: the cells hold `0.0` and `1.0`, not `0` and `1`, so `COUNTIF(range,"1")` returns nothing. Independently, the deposited trained model stores a class weight of 29.048048, exactly 9,673 ÷ 333, confirming our analysis set is the authors' own.

**FAIR.** *Findable*: strong — a versioned, dated DOI identifying the exact snapshot. *Accessible*: strong — the record downloads over plain HTTP, no registration, no embargo. *Interoperable*: mixed — formats are open, but the similarity matrix has no row or column labels, no data dictionary exists, and nothing states the host embeddings are pre-averaged. *Reusable*: weak where it matters — the licence permits reuse, but `serotypesValencia.csv`, the two per-block spreadsheets and the raw Kaptive output are read by the published code and none were deposited, so the published analysis cannot be re-run from this record alone. **No file describes a person**: only strain and phage identifiers. The 28 clinical isolates come from hospital samples, so isolate provenance would need checking, and the deposit carries none.

## 7. Analysis plan

**Analysis table.** One row per tested pair, 10,006 rows: `strain`, `phage`; `block` (A or B, derived); `locus_group` (1–92 at the 90% threshold); `host_0…host_1279` and `phage_0…phage_1279`, the averaged embeddings; and the outcome **`interaction`**, coded 1 for a visible spot at 1:10 in triplicate and 0 otherwise, with untested pairs absent rather than coded 0.

**Columns that must not be used.** Blank cells, because a blank is not a measurement. `xgb_score` in `RBPbase.csv`, another model's confidence, which would mix model output into the inputs. `block`, which encodes the laboratory run. Anything derived from the outcome.

**Baseline first, then the model.** (1) *Phage popularity*: score a pair by that phage's positive rate in the training part, ignoring the bacterium. (2) *Nearest locus*: copy the profile of the most similar training strain; no learning. (3) *PhageHostLearn as published*. A claim of strain-level specificity requires beating **both**.

**Validation.** Grouped by locus group; **double-blocked**, holding back locus group *and* phage; and **cross-collection**, training on one block and testing on the other. The reference study groups only by host — its own code computes phage groups and never passes them to the splitter — so the second is our addition and the third has not been attempted. Grouping is fixed in advance from sequence similarity and never uses the outcome; no feature selection is performed.

**Measure and interval.** ROC AUC on out-of-fold predictions; hit ratio at *k* = 1, 5, 10, 20; precision and recall at the top-5 operating point, which the reference study does not report. Intervals by bootstrap over **strains**, 2,000 resamples, seed recorded — resampling pairs would understate the interval by roughly an order of magnitude. With 333 positives and 131 scorable strains, one point of hit ratio is about 1.3 strains, so differences below roughly three points cannot be called. The hit-ratio denominator is **131, not 200**.

*Empty results table — every method, threshold and split; denominator 131 strains*

| Threshold | Split | Method | ROC AUC (95% CI) | hit @ 5 | hit @ 10 | Precision @ 5 | Recall @ 5 |
|:--|:--|:--|:--|:--|:--|:--|:--|
| 100 / 95 / 90 / 85% | grouped by locus | popularity · nearest locus · PhageHostLearn | | | | | |
| 90% | double-blocked | the same three | | | | | |
| — | A → B and B → A | the same three | | | | | |

*Figures*: the pipeline; the funnel; hit ratio against *k*, one line per method and one panel per threshold; positive rate by block with losses marked.

**Sensitivity check.** Repeat every comparison at 100, 95, 90 and 85% identity. Reading rule fixed now: if the ordering of model and baselines changes with the threshold, the conclusion belongs to the threshold, not the method.

## 8. Claim and limits

**Claim.** This study could support a claim about how well phages can be **ranked** for *Klebsiella* strains like these — 200 strains, 105 phages, one collection, 10,006 spot tests — but could not establish that a top-ranked phage would treat an infection.

**What would make us say the model does not work, decided now.** If the model's interval overlaps the phage-popularity baseline at the 90% threshold, we report **no clear gain**, exactly as we would report success. No prior study fixes a minimum worthwhile gain, so the interval decides rather than a target.

**Alternative explanations the design cannot rule out.** First, **broad host range rather than strain specificity**: a model that learns which phages are generally infectious ranks well without using the bacterium. Our reproduction indicates this is live — the score correlates 0.93 with a phage's overall positive rate and about 0.2 with the strain's, and one phage appears in the top five of all 30 validation isolates. The reference study observes the same tendency and treats it as expected rather than as a threat to its claim. Second, **batch**: block, strain set and phage set are inseparable. Third, **selective testing**: 54% of the matrix was never tested, and not at random.

**Limits.** The outcome records **attachment, not killing** — from the authors' own methods — which constrains any model trained on these data whatever its ranking quality. 69 of 200 strains can never be scored. The O-locus is not modelled, so pairs acting through it are missed by construction, and defence systems are not modelled in the training strains, though the authors found 43 in the validation isolates. Our reproduction used grouped 10-fold cross-validation and single-linkage grouping, both stricter than the reference study's, so its figures are conservative rather than an exact replication.

## 9. Reproducibility and AI

**Repository.** `data/` holds the frozen package with its MD5 manifest; `canvas/` v0 unchanged and v1; `docs/` the data inventory, data dictionary, quality rule with its date, full pipeline table, analysis plan, findings from the authors' code and the decision log; `results/` the funnel as a CSV, the confounding tables and the empty results tables; `ai_assisted/` work run by an AI agent, kept separate on purpose. The README maps every folder and lists the rerun steps with expected numbers. To rebuild, another person needs the Zenodo record at v2 (the 342 MB genome archive is linked, not committed), the tool versions above, the 90% threshold, the bootstrap seed, and those README steps, which reproduce every checkpoint without code.

**Review and response.** Our draft quality rule graded strains by capsule-typing confidence. Instructor feedback established the package holds no typing output, so the rule could never have been applied; we withdrew it, replaced it with the locus-similarity proxy, and kept both entries in the decision log rather than deleting the first. Questions from the reviewing team in the final session, and our response, are recorded at the tag following this report.

**AI declaration.** Claude (Anthropic) was used to explain the reference study and course concepts, to structure the repository, and — separately from the required work — to reproduce the authors' pipeline and run the baseline comparisons in `ai_assisted/`. Every checkpoint number and the funnel were counted by hand by the team. **One thing it got wrong:** asked to rewrite an early section as though we held every Zenodo file, it carried that framing into four further steps and produced the capsule-typing quality rule above, which this package cannot compute; our instructor caught it. **One thing it could not verify:** that row *k* of `all_loci_score_matrix.txt` is the *k*-th strain of `Locibase.json` — unlabelled, and an assumption until we read the authors' code, where one index variable addresses both.

## References

Boeckaerts D, Stock M, Ferriol-González C, Oteo-Iglesias J, Sanjuán R, Domingo-Calap P, De Baets B, Briers Y. Prediction of *Klebsiella* phage-host specificity at the strain level. *Nature Communications* 15:4355 (2024). doi:10.1038/s41467-024-48675-6 · Data: doi:10.5281/zenodo.11061100 · Code: doi:10.5281/zenodo.11074747

McNair K et al. PHANOTATE: a novel approach to gene identification in phage genomes. *Bioinformatics* 35:4537–4542 (2019). · Boeckaerts D et al. Predicting bacteriophage hosts based on sequences of annotated receptor-binding proteins. *Scientific Reports* 11:1467 (2021). · Lam MMC et al. Kaptive 2.0. *Microbial Genomics* 8:000800 (2022). · Lin Z et al. Evolutionary-scale prediction of atomic-level protein structure with a language model. *Science* 379:1123–1130 (2023). · Chen T, Guestrin C. XGBoost: a scalable tree boosting system. *KDD '16* 785–794 (2016).
