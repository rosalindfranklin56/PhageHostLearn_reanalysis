# PhageHostLearn re-analysis

**BI27 Project 2 — Experimental Design and Data Reproducibility.** A design and
re-analysis of Boeckaerts et al. (2024), the PhageHostLearn system for predicting
*Klebsiella* phage–host specificity at the strain level.

## Question

The reference study builds a machine-learning system (PhageHostLearn) that ranks
phages for a bacterial strain using phage receptor-binding proteins (RBPs) and
the bacterium's capsule-locus (K-locus) proteins. We re-analyse that design and
ask a narrower question: **does the ranking depend on which bacterium it is, or
mostly on which phage it is?** We compare the published approach with baselines
that the reference study does not report, and we test it across the two
collection batches that the data contain. This is a design and re-analysis
project on public data, so we can say how well interactions can be ranked, but
not that a top-ranked phage would work therapeutically.

Reference study: Boeckaerts D, Stock M, Ferriol-González C, Jesús O-I, Sanjuan R,
Domingo-Calap P, De Baets B, Briers Y. *Prediction of Klebsiella phage-host
specificity at the strain level.* Nature Communications 15:4355 (2024).
DOI 10.1038/s41467-024-48675-6.

## Data

Two external sources, both public.

**1. Data — Zenodo record 11061100**, version v2, published 24 April 2024,
DOI [10.5281/zenodo.11061100](https://doi.org/10.5281/zenodo.11061100),
licence CC BY 4.0 (attribution required), 356.9 MB in 10 files.

Our `data/` folder holds the course data package (frozen `19.12.2026`), which is a
subset of that record plus three derived index files. Its own documentation is
`data/README.txt` and `data/MANIFEST_md5.txt`, both unchanged from the package.

| In `data/` | What one row is | Size |
|---|---|---|
| `phage_host_interactions.csv` | one strain; 132 phage columns | 70 kB |
| `strains_with_capsule_data.csv` | one of the 200 strains with K-locus data | small |
| `phages_with_genome.csv` | one of the 105 phages with a genome | small |
| `original_deposit/Locibase.json` | one strain, with its K-locus protein sequences | 1.5 MB |
| `original_deposit/RBPbase.csv` | one predicted RBP of one phage | 775 kB |
| `original_deposit/all_loci_score_matrix.txt` | 200 × 200 locus similarity scores | 752 kB |
| `original_deposit/phages/*.fasta` | one phage genome (105 files) | 1.8 MB |

Files of the Zenodo record that are **not** in this repository:

| Zenodo file | Size | Why not here |
|---|---|---|
| `klebsiella_genomes.zip` | 341.4 MB | over the GitHub 100 MB file limit; download from the record |
| `esm2_embeddings_loci.csv` | 3.1 MB | `<in `data/zenodo_extra/` — or delete this row if you did not add them>` |
| `esm2_embeddings_rbp.csv` | 6.8 MB | `<as above>` |
| `esm2_embeddings_loci_invitro.csv` | 473 kB | `<as above>` |

**2. Code — the authors' own repository**,
[github.com/dimiboeckaerts/PhageHostLearn](https://github.com/dimiboeckaerts/PhageHostLearn),
archived at DOI [10.5281/zenodo.11074747](https://doi.org/10.5281/zenodo.11074747).
We read it but did not re-run it. What it settled, and what it revealed, is in
`docs/upstream_code_findings.md`.

The spot-test labels for the 28 clinical isolates of the paper's *in vitro*
validation are in the paper's Supplementary Datasets 1–3 and are **not** in the
Zenodo record.

## Team

| Name | GitHub username | Main responsibility |
|---|---|---|
| `Olha Vlasiuk` | `@rosalindfranklin56` | `Data audit and the join: steps 2–4, the funnel and the two blocks. Quality rule, step 5. Repository, README and AI declaration. Canvas fields 3, 5, 6, 9` |
| `Yaroslav Turchenko` | `<@Yaroslav-2002` | `Upstream code review and what it settled, step 3. Similarity threshold and grouping, step 5. Analysis plan, baselines and splits, steps 8–10. Canvas fields 4, 7, 8` |
| `Daryna Pomonarenko` | `<@darynaponomarenko26` | `Feature definitions and label handling, steps 3–4. Precision, recall and intervals, step 9. Pooling and sensitivity checks, step 11. Canvas fields 2, 7, 10` |

## Repository structure

| Folder / file | What is inside | Step |
|---|---|---|
| `canvas/ED_reading_v0.md` | the design canvas as handed to us, unchanged | 1 |
| `canvas/ED_reading_v1.md` | our canvas: 10 fields, including what we take from the study and what we change | 1, 9–11 |
| `data/` | frozen data package, `README.txt`, `MANIFEST_md5.txt` | 2 |
| `data/checkpoint_table.md` | dataset choice, what worries us, expected vs our number | 2 |
| `docs/data_inventory.md` | every file: level (primary / processed / derived), flag OK / CAUTION / DO NOT USE, reason | 3 |
| `docs/upstream_code_findings.md` | what the authors' code confirms, what is wrong in it, which files were never deposited | 3, 6 |
| `results/funnel.csv` | the join and every filter: pairs and positives before, after, lost, and who was lost | 4 |
| `docs/quality_rule.md` | the quality rule, **with the date it was fixed**, computable from the files we have | 5 |
| `results/confounding_tables.md` | what travels together: the two collection blocks, lost strains, lost phages | 6 |
| `docs/data_generation.md` | how the data were made (spot tests at 1:10, in triplicate) and what we would measure instead | 7 |
| `docs/pipeline_table.md` | PHANOTATE → RBP detection → Kaptive → ESM-2 → XGBoost, one row per step, with a pass rule fixed in advance | 8 |
| `docs/analysis_plan.md` | **baselines first**, then the model; the split; the measure and its interval; one sensitivity check | 9 |
| `docs/data_dictionary.md` | every column of the analysis table: meaning, unit, missing code, source | 9 |
| `docs/reanalysis_rationale.md` | the numbers behind each proposed change, so the changes are conclusions and not good practice | 9–10 |
| `results/empty_tables.md` | empty results tables and the list of figures | 10 |
| `docs/decision_log.md` | every decision, with a date and the alternatives considered | all |
| `ai_assisted/` | work carried out by an AI agent, not counted by hand — kept separate on purpose; see `ai_assisted/README.md` | — |
| `report/report.md`, `report/report.docx` | the five-page report | 11–12 |

## How to rerun

All counting required by the project was done in a spreadsheet (Excel or Google
Sheets), with no code. Anything that needed code is in `ai_assisted/` and is
declared below.

1. Download this repository (Code → Download ZIP).
2. Check the data. On Windows run `certutil -hashfile data/<file> MD5` for each
   file and compare with `data/MANIFEST_md5.txt`. The values are for the files
   as stored; if git rewrote line endings to CRLF the values will differ.
3. Open `data/phage_host_interactions.csv`: **215** strain rows × **132** phage
   columns = **28,380** cells.
   **Trap:** the cells hold `0.0` and `1.0`, not `0` and `1`. `COUNTIF(range,"1")`
   returns 0 matches. Count with the number `1`, or with `"1.0"`.
   Counts: **12,505** zeros, **465** ones, **15,410** blank, so **12,970** pairs
   were actually tested.
4. `data/strains_with_capsule_data.csv` lists **200** strains;
   `data/phages_with_genome.csv` lists **105** phages.
5. The join: keep only the 200 strains and the 105 phages. Of the 21,000 cells,
   **10,006** were tested and **333** are positive (3.33%). This matches the
   paper, which reports 10,006 spot tests and 333 confirmed interactions.
6. The loss: 12,970 − 10,006 = **2,964** tested pairs dropped, carrying
   465 − 333 = **132** positives. Split by cause: **885** the strain has no
   K-locus data, **1,674** the phage has no genome, **405** both.
7. The two blocks. Count non-blank cells per strain: **77** strains were tested
   against 86 phages (block A) and **138** against 46 (block B); 77 + 138 = 215.
   After the join, block A is 62 strains × 59 phages = **3,658** pairs with
   **180** positives, block B is 138 × 46 = **6,348** pairs with **153**
   positives (3,658 + 6,348 = 10,006; 180 + 153 = 333).
8. Every loss is in block A: all **15** dropped strains
   (K2, K21, K23, K27, K28, K40, K45, K48, K52, K53, K67, K69, K70, K71, K72)
   and all **27** phages without a genome. Block B loses nothing.
9. Positive rate: block A **4.92%** after the join, block B **2.41%**.
10. Units that can never be scored: **69** of the 200 strains and **12** of the
    105 phages have no positive at all after the join. Any hit-ratio figure
    therefore has a denominator of 131 strains, not 200.
11. `original_deposit/Locibase.json`: **200** entries, **3,880** protein
    sequences, mean 19.4 per strain, range 10–25.
12. `original_deposit/RBPbase.csv`: **274** data rows over **105** phages.
13. `original_deposit/all_loci_score_matrix.txt`: **200 × 200**, tab-separated,
    **no row or column labels**, symmetric, diagonal 1.0. Row *k* is the *k*-th
    key of `Locibase.json` — confirmed from the authors' code, see
    `docs/upstream_code_findings.md`.
14. Compare everything with `data/checkpoint_table.md` and `results/funnel.csv`.

No model was trained as part of the required work: section 9 of the report is a
plan, not a result.

## Quality rule

Fixed on `<DATE>`, before any result was looked at, and written in
`docs/quality_rule.md`. The rule uses only what the package contains. The
package has no strain-to-KL-type column and no Kaptive confidence levels, so the
rule groups strains by locus similarity from `all_loci_score_matrix.txt` above a
chosen threshold, as a **proxy** for capsule type. At 100% identity this gives
184 groups (175 of them single strains); at 90% it gives 92 groups (57 single).
The proxy and the row-order assumption behind it are stated in one sentence in
the report, section 6.

## Claim and limits

Our claim applies to this collection only: 200 *K. pneumoniae* strains and 105
phages from the Valencia collections, 10,006 spot tests, 333 confirmed
interactions. We will say whether ranking phages for a strain is better than
baselines that ignore the bacterium, and whether it survives being tested on the
other collection block.

The label is the limit. A positive is a visible spot at a 1:10 phage dilution,
which the authors state reflects the initial RBP–receptor interaction and not
necessarily productive replication. **No model built on these labels can
predict therapeutic usefulness**, whatever its ranking quality. Further limits:
54% of the strain × phage table was never tested and not at random, the two
blocks differ in which phages were used, the O-locus and phage defence systems
are not modelled, and 69 strains cannot be scored at all. Full text in report
section 8.

## AI declaration

**Tool:** Claude (Anthropic), used through the chat interface, `<dates>`.

**What it was asked:** to explain the reference study and the course concepts, to
set up the structure of our working notebook and of this repository, to describe
how to carry out each spreadsheet step, and — separately from the required work
— to reproduce the authors' pipeline and run the baseline comparisons now in
`ai_assisted/`. Every checkpoint number in `data/checkpoint_table.md` and
`results/funnel.csv` was counted by hand in a spreadsheet by the team and
matched against the guide. We reviewed and rewrote all drafted text.

**One thing it got wrong:** asked to rewrite our Step 3 "as if we have access to
every Zenodo file", it carried that framing into Steps 4, 5, 6, 9 and 10, and
produced a quality rule based on Kaptive confidence levels and a count of
KL-types from "our own Kaptive run". Neither is possible with this package:
there is no KL-type column and no Kaptive output in it. Our instructor's
feedback caught this, and the rule in `docs/quality_rule.md` was rewritten to
use locus similarity instead.

**One thing it could not verify:** that row *k* of `all_loci_score_matrix.txt`
is the *k*-th strain of `Locibase.json`. The file carries no labels. It was an
assumption until we read the authors' code, where the same index is used for
both; it is now documented in `docs/upstream_code_findings.md`.

## Hand-in

final_report.md in report/ and canvas.md in canvas/.

## Licence and attribution

**Our own work.** The documents in `docs/`, `canvas/`, `results/` and `report/`
are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The scripts in `ai_assisted/` are released under the MIT licence. See `LICENSE`
and `LICENSE-MIT`.

**The data in `data/`** are not ours to license. They come from Zenodo record
[10.5281/zenodo.11061100](https://doi.org/10.5281/zenodo.11061100) under CC BY 4.0
and remain under it. Anyone reusing them must cite Boeckaerts et al. (2024) and
the record DOI:

> Boeckaerts D, Stock M, Ferriol-González C, Oteo-Iglesias J, Sanjuán R,
> Domingo-Calap P, De Baets B, Briers Y. Prediction of *Klebsiella* phage-host
> specificity at the strain level. *Nature Communications* 15:4355 (2024).
> doi:10.1038/s41467-024-48675-6 · Data: doi:10.5281/zenodo.11061100

**The authors' code**, read but not redistributed here, is under the licence
stated in [their repository](https://github.com/dimiboeckaerts/PhageHostLearn).
