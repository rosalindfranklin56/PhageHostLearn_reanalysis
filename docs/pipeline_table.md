# Processing pipeline (Step 8)

Feeds report §5. Draw the figure there; this is the full table.

Column "Authors did it?" says whether the step is already done in the deposit.
Where it is, our pass rule is a **check on the deposited file**, not a re-run:
the deposited matrix stays the analysis input and any difference is reported.

## Route A: phage genome to RBP features

| # | Step | Authors did it? | Tool and version | Input → output | What you look at | Why | Pass rule (fixed in advance) |
|---|---|---|---|---|---|---|---|
| 1 | Phage genome | Y | — | assembly → FASTA, one file per phage | one contig per phage; length; GC; ambiguous bases; terminal repeats | an unresolved genome end can truncate a gene | 105 files present; md5 matches the manifest; a file with more than one contig or with non-ACGT bases is flagged |
| 2 | Gene calling | Y | PHANOTATE v1.5.0 | FASTA → protein sequences | number of genes per genome | wrong gene calls give wrong proteins | re-run only as a comparison; differences reported, deposit stays the input |
| 3 | RBP detection | Y | PhageRBPdetection v2.1.3 (HMM bit scores + ProtBert + XGBoost) | proteins → `RBPbase.csv` | RBPs per phage; `xgb_score` distribution | this is a **model inside the pipeline**, so its errors enter the features | 274 rows over 105 phages; `xgb_score` is never used as a feature downstream |
| 4 | Length filter | Y | — | proteins → kept proteins | 200-1500 aa window | removes fragments and non-RBP hits | all 274 deposited rows already satisfy it, checked |
| 5 | ESM-2 embedding | Y | ESM-2 v1.0.3, `t33_650M_UR50D` | protein → 1,280 numbers | one row per protein | per-protein vectors are what make phage-side pooling changeable | 274 rows x 1,280; row keys match `RBPbase.csv` |
| 6 | Pool per phage | Y (mean) | — | 274 vectors → 105 vectors | min and max RBPs per phage (1 and 8) | a phage has several RBPs; pooling choice is ours to make | mean pooling as published; max pooling tested and rejected (see `docs/reanalysis_rationale.md` §6) |

## Route B: bacterial genome to host features

| # | Step | Authors did it? | Tool and version | Input → output | What you look at | Why | Pass rule (fixed in advance) |
|---|---|---|---|---|---|---|---|
| 1 | Bacterial genome | Y | — | assembly → FASTA | contigs; N50; total length; GC | a fragmented assembly can split the K-locus | the genome we checked (33KP-HG) has 119 contigs, 5,532,610 bp, N50 195,684, GC 57.3%; flag any genome whose K-locus spans a contig break |
| 2 | K-locus typing | Y | Kaptive v2.0.0 (needs BLAST+) | FASTA → K-locus genes | typing confidence; missing genes | when genes are missing Kaptive substitutes the best-matching reference gene, so some "observed" proteins are reference proteins | **not checkable here**: the Kaptive output was never deposited (`docs/upstream_code_findings.md`) |
| 3 | K-locus proteins | Y | — | genes → `Locibase.json` | proteins per strain | these are the host features | 200 entries, 3,880 proteins, mean 19.4, range 10-25 |
| 4 | ESM-2 embedding | Y | ESM-2 v1.0.3, `t33_650M_UR50D` | protein → 1,280 numbers | — | — | — |
| 5 | Pool per strain | Y (mean) | — | proteins → one vector per strain | — | **the deposit contains only the pooled result**, so this step cannot be changed without re-running ESM-2 on 3,880 proteins | 200 rows x 1,280; row order equals the key order of `Locibase.json` |

## Route C: the analysis table

| # | Step | Authors did it? | Tool | Input → output | What you look at | Why | Pass rule (fixed in advance) |
|---|---|---|---|---|---|---|---|
| 1 | Join | Y | spreadsheet (ours) | interaction table + two index lists → 10,006 pairs | pairs and positives lost, by cause | this is where units are lost | 10,006 pairs and 333 positives, matching the paper; losses as in `results/funnel.csv` |
| 2 | Concatenate features | Y | — | 1,280 + 1,280 → 2,560 | — | host first, then phage (verified) | 2,560 columns |
| 3 | Locus grouping | Y | `all_loci_score_matrix.txt` | similarity → group ids | groups and singletons per threshold | decides the quality tier and the split | thresholds and counts in `docs/quality_rule.md` |

## How we would run it, and how versions are recorded

`<TEAM: answer the template's three questions here. (1) Step by step, in Galaxy,
or through a workflow manager — the course offers phage-assembly-nf and
nf-core/bacass — and why. (2) How you record software versions: a container, or
the pipeline's own version report. (3) Which step assigns the quality tier and
where a unit can be lost — Route C step 1 loses units, Route B step 3 assigns the
tier.>`
