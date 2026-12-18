# Design canvas v0 (as handed to us, unchanged)

## 0. Title block (not counted)

(Project title, team number, members with GitHub usernames, the repository link and tag, and the date.)

### Klebsiella pneumoniae Phage Prediction, team 2

Yaroslav-2002, rosalindfranklin56, darynaponomarenko26

12/12/2026

## 1. Summary (about 150 words)

Write it last: the question, the design in one sentence, the data, the main processing and analysis steps, what the data audit showed, and the main limit.

## 2. Question and reference study (about half a page)

**The question**

"Do genome features of a strain and a phage predict a visible spot better than a baseline that knows only the capsule type?"

This is predictive study on secondary observational data (not descriptive, exploratory, or hypothesis-testing)

- **The reference study.**

  **Boeckaerts et al., Nature Communications 15:4355, 2024 )**

  **What it asked:** How to predict phage–bacteria interactions at the strain level for multidrug-resistant *Klebsiella pneumoniae* to rank and prioritize top phage candidates for laboratory testing [606–607, 1216].

  **What it measured & technology:** Collected 105 phage genomes and 200 bacterial genomes from I2SysBio (Valencia, Spain) with 10,006 in vitro spot tests (333 positive, 3.33% at 1:10 phage dilution)[6]. Extracted phage RBPs (via PHANOTATE v1.5.0 and PhageRBPdetection v2.1.3, length 200–1,500 aa) and bacterial K-locus proteins (via Kaptive v2.0.0), embedded them into 1,280-dimensional vectors using ESM-2 (`t33_650M_UR50D`, v1.0.3), averaged per organism, and concatenated them into 2,560-dimensional pair vector.

  **What it concluded:** PhageHostLearn demonstrates the feasibility of strain-level phage–host prediction and outperforms an informed microbiologist baseline in ranking top candidates for laboratory validation [613–614].

- **What your study takes from it, and what it changes.**

## 3. Study design (about half a page)

- **Units.**

  observational unit = one strain-phage pair (one spot test); sampled units = strains and phages; grouping unit = capsule (K-locus) type. The unit of inference (what the claim is about) = new strains.

- **The comparison.** The full model (ESM-2 embeddings of the host capsule locus proteins plus the phage RBPs) is compared against a capsule-only baseline that predicts a phage's historical hit rate across training strains of the same K-type. The comparison is quantified as the paired gain, Δ AUROC = AUROC\_full − AUROC\_baseline, with 95% bootstrap intervals resampled at the unit of inference. **Nothing was assigned:** this is secondary observational data with no investigator-controlled intervention, so there is no experimental unit. The design type is **observational with found blocks** (the two pre-existing testing series, Block A and Block B).

- **Clustering.** Block and phage library travel together. Blocks A and B share zero strains and zero phages, so the twofold difference in positivity rate (4.92% in A vs 2.41% in B) is entangled with phage library, bacterial collection and testing lab; no model can separate them. The join makes it worse: all 2,964 lost pairs — every one of the 15 dropped strains and 27 dropped phages — come from Block A alone, which shrinks 44.8%.

- **The missing experiment.**

  prospective, randomised multi-arm trial. **Units:** fresh clinical *K. pneumoniae* isolates, each lawn an experimental unit. **Comparison arms:** the model's top-5 phages, a microbiologist's top-5, and 5 phages chosen at random. **Randomisation:** plates partitioned into blocks, each block holding all three arms so block cannot track arm. **Controls:** negative broth and a positive isolation host. **Replication:** every spot confirmed by serial-dilution plaque assay (EOP) to prove productive infection, not clearing from without.

## 4. Data generation: what is measured, and how (about three quarters of a page)

For each layer of data (genome, expression, phenotype, clinical record), answer these questions.

| Question | What to write |
|---|---|
| Material | What biological material is sampled, from what, when, and how it is stored. For example, a bacterial isolate from a frozen stock, or whole blood at ICU admission |
| Technology | Platform and chemistry (Illumina, Ion Torrent, Nanopore, PacBio, microarray), read type and length, single- or paired-end |
| Library and depth | Library preparation; target depth (genomes) or reads per sample (RNA-seq); why this amount |
| Why this technology | What the question needs from it, and what this chemistry cannot do. Examples: short reads break at repeats and on plasmids; a microarray measures only the genes it has probes for |
| Phenotype assay | Method, standard and replication: broth microdilution with a stated breakpoint standard; spot test or efficiency of plating in triplicate; outcome definition and time window |
| Files obtained | The file types this step produces (FASTQ, FASTA, CEL, count matrix, MIC table, record extract) and their approximate size |
| Public data | If someone else generated the data, which of the above is stated in their records, which is "not stated", and whether it is good enough for your question |

## 5. Processing pipeline: from raw files to an analysis table (about one page)

Draw the pipeline as a figure: one box per step, with arrows from raw files to the final table. Then give a table with one row per step.

| Step | Tool and version | Input → output | What you look at | Why it matters | Pass rule (fixed in advance) |
|---|---|---|---|---|---|
| e.g. read quality | FastQC, summarised with MultiQC | FASTQ → HTML report | Per-base quality, adapter content, GC distribution, duplication | Bad reads give false variants and broken assemblies | e.g. median Q ≥ 30; adapters removed |

Also say:

- whether you would run the steps one by one, in Galaxy, or through a workflow manager (the course pipeline phage-assembly-nf, nf-core/bacass, nf-core/rnaseq), and why;
- how you would record software versions (a container, the pipeline's version report);
- which step decides the quality tier (Gold, Silver, Bronze) of each unit, and where a unit can be lost.

The guidance tables at the end of this document list the usual steps and tools for each project. They are a starting point: choose, justify, and say what you would check.

## 6. Data sources, quality and FAIR (about three quarters of a page)

- **A sources table.** For each source give the repository, the identifier with its version, the freeze or download date, the licence, and whether the data are primary, processed or derived.
- **The quality rule**, as committed before any result was seen. P1 teams decide whether Bronze isolates are in or out of the primary analysis, and record the decision in the decision log.
- **The funnel.** Give the number of units at the start, after each join and after each filter, and say who was lost.
- **The data audit.** Give the checkpoint numbers you reproduced from the package: what matched, what did not, and why.
- **FAIR.** One sentence per letter for your main source, with evidence. Say whether any data describe people and what that limits.

## 7. Analysis plan (about three quarters of a page)

- **The analysis table:** one row per unit, with the outcome (exact definition and coding) and the features or factors.
- **Columns that must not be used, and why.**
- **The baseline first, then the main comparison or model.**
- **Validation:** what is kept together in the split, and where any feature selection happens.
- **The measure and its interval method.** Say whether there are enough units or events.
- **The empty results tables and figures**, with headers and row labels but no numbers.
- **One sensitivity check:** the setting you would change to test whether the result holds.

## 8. Claim and limits (about half a page)

- **The claim** you expect to be able to make: "This study could support ... in [population], but could not establish ...".
- **What would make you say "no difference" or "the model does not work",** decided now.
- **The alternative explanations the design cannot rule out.**

## 9. Reproducibility and AI (about a quarter of a page)

- **What is in the repository** and how to find it.
- **What another person needs** to rebuild your pipeline and analysis: versions, parameters and seeds.
- **What the reviewing team asked** in the final session, and what you changed in response.
- **The AI declaration.**

## References (not counted)

Include the reference study, every data source with its identifier, every tool you name (with its paper or documentation), and the concept slides' sources you used.

## Appendices in the repository (not counted)

- Canvas versions
- Data inventory with quality flags
- Data dictionary of the analysis table
- The full pipeline table, if it does not fit in section 5
- Decision log: date, decision, alternatives, reason
