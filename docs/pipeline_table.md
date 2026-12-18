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

### How we would run it, and how versions are recorded

**First, what we are actually running.** Routes A and B were executed by the
authors before the data reached us, so we re-run nothing upstream. Our pipeline
work is of two kinds: verifying the deposited files against the pass rules above,
and performing the join in Route C ourselves, in a spreadsheet. The answers below
therefore describe how we would run the pipeline if we generated the data, which
is what the template asks.

**1. Through a workflow manager, not step by step and not in Galaxy.**
Routes A and B are the same handful of steps repeated over 105 phage genomes and
200 bacterial genomes — a loop, not a one-off. A manager (nf-core/bacass for the
bacterial assemblies, phage-assembly-nf for the phages) resumes without redoing
finished work, writes its own record of what ran, and moves to another machine
unchanged, which is exactly what the cross-team rerun requires.

Galaxy would be defensible for a single teaching run: it keeps a visible history
and needs no command line. We reject it here because the record then lives inside
one Galaxy instance rather than in our repository, and because 305 genomes is
tedious through a GUI. We reject step-by-step execution outright: it is the only
option where capturing a version depends on somebody remembering to write it down.

**2. Both a container and the pipeline's own version report, with different jobs.**
The container — one image, or a conda lock file, with its digest recorded —
defines what *can* run, and is what makes the rerun reproducible. The pipeline's
version report (nf-core writes `software_versions.yml`, surfaced in MultiQC)
records what *did* run, and is the evidence. The first is an input, the second is
an output, and we commit both next to the results under the `report-v1` tag.

Two things we would record that a version report alone misses: the **Kaptive
reference database version**, because a typing call depends on the database and
not only on the tool, and the **random seeds** for every split and bootstrap.

For the work we actually do, there is no pipeline to report versions: we record
the tool versions as stated in the reference paper (table above), note that we
could not verify them against the deposit, and record the date the data package
was frozen and the spreadsheet application used for the counts.

**3. Where the quality tier is assigned, and where units are lost.**
The tier is assigned on the host side, at Route B step 3, as soon as the K-locus
proteins exist: the tier is computed from locus similarity between strains, so it
cannot be assigned before those proteins are available, and nothing downstream
changes it.

Units are lost at **Route C step 1, the join**, and only there: 2,964 tested pairs
carrying 132 confirmed interactions, broken down by cause in `results/funnel.csv`
(885 pairs where the strain has no K-locus data, 1,674 where the phage has no
genome, 405 where both are missing). Nothing after the join drops a row.

Units were also lost upstream, before the deposit, and we can only see them as
absences: a phage whose genome was never assembled produces no RBP entry, and a
strain whose K-locus could not be typed produces no `Locibase` entry. Fifteen
strains and twenty-seven phages are in that state, and all of them belong to
block A.
