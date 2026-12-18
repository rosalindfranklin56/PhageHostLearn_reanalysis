Experimental design canvas — v1
===============================

TEAM-REVISED (v1) / TEN FIELDS / revised from the instructor-written starter v0

  ------------------------------------------- -------------------------------------------
  Name(s) / group                             Group 2 — @Yaroslav-2002,
                                              @rosalindfranklin56, @darynaponomarenko26

  Case / project                              Predicting phage susceptibility from
                                              bacterial and phage genomes (Klebsiella
                                              pneumoniae × phage interaction matrix)

  Stage / version                             Canvas v1 — after the data search and the
                                              reproduction

  Date                                        2026-12-19

  Reference study                             Boeckaerts et al., Nature Communications
                                              15:4355 (2024) — PhageHostLearn

  Data                                        Zenodo 11061100 v2, published 24 April
                                              2024, CC BY 4.0
  ------------------------------------------- -------------------------------------------

<TEAM: add who owned which fields before hand-in.>

Numbers marked confirmed were counted by the team in a spreadsheet from the course data
package. v0 asked for them to be confirmed after the data search; this version does
that. Where v1 departs from v0, the v0 wording is kept under Changed from v0.

----------------------------------------------------------------------------------------


==========================
1 | Question and objective
==========================

Question: Does the published model’s ranking of phages for a strain depend on which
bacterium it is, or mostly on which phage it is?

Objective: a design audit and re-analysis of a published predictive model — not a new
model. We reproduce the published pipeline, then test it against baselines and splits
the reference study does not report.

Purpose: predictive, evaluated critically. Not descriptive, not hypothesis-testing in
the biological sense.

Changed from v0. v0 asked which genomic features (capsule locus, LPS, defence systems,
RBPs, depolymerases) best predict infection, with “feature-importance exploration” as a
second objective. We narrowed this for two reasons. The deposited package contains only
capsule-locus proteins and phage RBPs — LPS, depolymerases and defence systems are not
in it, so most of v0’s feature list is unavailable. And we deliberately dropped
feature-importance ranking: which features a tree ensemble leans on is a hypothesis
about the model, not evidence about biology.


===============================================
2 | Hypothesis, prediction and measured outcome
===============================================

Prediction task: binary — will a visible spot appear for this bacterium × phage pair.

Measured outcome (as it actually exists): a visible clearing in a spot test at a 1:10
phage dilution, read in triplicate, recorded as 1 or 0. EOP is not available in the
deposited data.

Challenge criterion: the model must clearly outperform both 1. a phage-popularity
baseline — scores a pair by that phage’s positive rate in the training part, ignoring
the bacterium entirely; 2. a nearest-locus baseline — copies the interaction profile of
the most similar training strain; no machine learning.

Judged by ROC AUC and hit ratio at k under grouped cross-validation, with intervals
bootstrapped over strains.

Changed from v0. v0 proposed “lysis or log10 EOP” and a challenge baseline “using only
bacterial lineage (MLST or core-genome cluster)”. EOP is not in the package: only the
binarised spot call. And no MLST or core-genome data were deposited, so lineage cannot
be computed; we replaced that baseline with the two above, one of which is stricter than
v0’s because it uses no host information at all.

The limit this field creates. The authors state that a visible spot reflects the initial
RBP–receptor interaction, not necessarily productive replication. Lysis from without
produces a clear spot with no killing. No model trained on this outcome can predict
therapeutic usefulness, whatever its ranking quality.


=========================
3 | Units and sample size
=========================

  Level                                        Count         Status
  -------------------------------------------- ------------- ------------------------------
  Bacterial strains in the interaction table   215           confirmed
  Phages in the interaction table              132           confirmed
  Cells in the table                           28,380        confirmed
  Pairs actually tested                        12,970        confirmed
  Strains with capsule data                    200           confirmed
  Phages with a genome                         105           confirmed
  Pairs in the analysis set                    10,006        confirmed; matches the paper
  Confirmed interactions                       333 (3.33%)   confirmed; matches the paper
  Strains that can be scored at all            131 of 200    confirmed

Observational unit: one strain × phage pair.

Unit of inference: the strain. The question is “which phage for this strain”, so every
interval and every resampling works over strains, not pairs. Pairs sharing a strain are
not independent; bootstrapping over 10,006 pairs instead of 131 strains would understate
the interval by about an order of magnitude.

Scope: the Valencia Klebsiella collections and this phage panel, under the laboratory
conditions of the source studies.

Changed from v0. v0 estimated 80–150 strains, 15–30 phages and 1,200–3,000 pairs, “to be
confirmed after the data search”. The real collection is larger: 200 strains, 105
phages, 10,006 pairs. v0 did not name a unit of inference; we add it, because it is the
easiest place to produce a wrong confidence interval.


========================
4 | Comparison structure
========================

Comparison: three methods on identical splits — phage-popularity baseline, nearest-locus
baseline, PhageHostLearn as published.

Structure: the matrix is NOT fully crossed. 15,410 of 28,380 cells, 54% of the table,
were never tested, and the blocked design decided which. These are missing not at random
and are excluded rather than imputed.

Splits. Observations sharing a host or a phage are not independent, so:

  -----------------------------------------------------------------------------------------
  Split                         What it answers               Held together
  ----------------------------- ----------------------------- -----------------------------
  Grouped by locus similarity   a strain with no close        the whole locus group
                                relative in training          

  Double-blocked                a new strain and an unseen    locus group and phage
                                phage                         

  Cross-collection (A↔B)        another collection entirely   the whole block
  -----------------------------------------------------------------------------------------

Changed from v0. v0 described a “crossed matrix (each phage tested against each
isolate)” — the data are not crossed, and this is the single largest factual correction
we make to the starter. v0 proposed grouping “by bacterial lineage and by phage
cluster”; the reference study’s own code computes phage groups and then never passes
them to the splitter, so only the host side is grouped there. Our double-blocked split
restores v0’s intent.


===============================
5 | Co-variation and allocation
===============================

The data are two batches. Counting non-blank cells per strain splits the 215 strains
cleanly: 77 were tested against 86 phages, 138 against 46. Nothing falls in between.
Nothing in the deposited files names the batch; we recovered it by counting.

            Strains   Phages   Pairs   Positives   Positive rate
  --------- --------- -------- ------- ----------- ---------------
  Block A   62        59       3,658   180         4.92%
  Block B   138       46       6,348   153         2.41%

What travels together. Block, strain set, phage set and laboratory run are confounded
with each other and with the positive rate, which differs twofold between blocks. They
cannot be separated with these files.

Loss is not even either. All 15 strains and all 27 phages dropped at the join are in
block A; block B loses nothing.

Allocation: none. This is observational with found blocks — nobody randomised, blocked
or balanced anything. The block structure is an accident of how the collections were
assembled.

How we use it: block is never a predictor — it encodes the laboratory run, not biology.
It is used only to form the cross-collection split, which is the strongest external test
these files allow.

Changed from v0. v0 listed relatedness, prophage carriage, assay format and MOI as
confounders. Prophage carriage and MOI are not recorded in the package and assay format
is constant, so those cannot be assessed; the batch structure, which v0 did not
anticipate, replaces them as the dominant confounder.


================================
6 | Controls and bias safeguards
================================

Controls in the source assays: the deposited files carry no control results — no
propagation-host positive, no buffer negative. Whether they were run is reported only in
the source publications. Recorded as not verifiable from this package.

Our bias safeguards, fixed before any result:

-   Baselines first. The report template requires a baseline before the main comparison;
    the reference study reports none. Without one, no part of the score can be
    attributed to learning rather than to the structure of the data.
-   A pre-registered failure condition. If the model’s interval overlaps the popularity
    baseline at the fixed threshold, we report no clear gain, and we report it the same
    way we would report success.
-   A quality rule with a date, fixed before results were looked at, and computable from
    the files we hold (see field 8).
-   No column derived from the outcome enters the features. In particular xgb_score in
    RBPbase.csv is the RBP detector’s own confidence and is never used as a feature.
-   Objective criterion for the label: we accept the deposited binary call as it stands
    rather than re-reading plates we cannot see, and we state in the claim what that
    call does and does not mean.

Changed from v0. v0’s flag for “turbid or semi-clear spots” cannot be applied: the
deposit holds only the binarised call, with no turbidity information. v0 did not list
baselines as a bias safeguard; we promote them to the top, because the absence of one is
the single thing that most changes what can be concluded.


=============================
7 | Replication and precision
=============================

Replication in the source: spot tests in triplicate at a tenfold dilution.
Replicate-level results are not deposited — only the consensus call. Two dilutions (1:10
and 1:10³) exist only for the 28-isolate in vitro validation, in the paper’s
Supplementary Datasets 1–3, not on Zenodo.

Precision: 333 positives over 10,006 pairs (3.33%); 131 scorable strains. One point of
hit ratio is about 1.3 strains, so differences under roughly three points cannot be
called.

Intervals: bootstrap over strains, 2,000 resamples, seed recorded.

Reported metrics: ROC AUC; hit ratio at k = 1, 5, 10, 20 with the denominator stated as
131; and precision and recall at the top-5 operating point, which the reference study
does not report.

Changed from v0. v0 asked for “mean log10 EOP and variation between replicates” —
neither is in the deposit, so this is recorded as not specified in the source rather
than invented. v0 asked for cross-validated performance with confidence intervals; we
keep that and add the resampling unit, which v0 left open.


============================
8 | Measurement and platform
============================

Platform as actually used by the reference study, and already spent before the data
reached us:

  Step                   Tool                                           Version
  ---------------------- ---------------------------------------------- ---------
  Phage gene calling     PHANOTATE                                      1.5.0
  RBP detection          PhageRBPdetection (HMM + ProtBert + XGBoost)   2.1.3
  Capsule locus typing   Kaptive                                        2.0.0
  Protein embedding      ESM-2 t33_650M_UR50D                           1.0.3
  Model                  XGBoost (depth 7, lr 0.3, 250 trees)           1.5.0

Limitations we can state:

-   When Kaptive cannot find a gene it substitutes the best-matching reference gene, so
    some “observed” proteins are reference proteins. Not checkable here: the Kaptive
    output was never deposited.
-   Host-side embeddings are deposited already averaged per strain, so host aggregation
    cannot be changed without re-running ESM-2 over 3,880 proteins. Phage-side vectors
    are per protein, so phage aggregation can be changed.
-   Phage genomes are deposited as single unwrapped lines, so an undocumented
    post-processing step ran. The genome we inspected (S13d, 46,281 bp) has no terminal
    repeats — its ends are unresolved, and nothing says so.
-   Defence-system annotation (DefenseFinder, PADLOC) was not run on the training
    strains, although the authors found 43 systems in the clinical isolates and say such
    systems belong in the model.

Our quality rule (fixed <DATE>). The package has no strain-to-capsule-type column and no
typing output, so a rule based on typing confidence could never be applied. Strains are
grouped by capsule-locus similarity above a fixed threshold as a stated proxy for type:

  Threshold               Groups     Single-strain groups
  ----------------------- ---------- ----------------------
  100%                    184        175
  95%                     110        71
  90%                     92         57
  85%                     87         53
  The paper’s own count   89 types   45 singletons

At 90% the proxy lands on 92 groups against the paper’s 89 types; that agreement is our
evidence that it is usable. The row order of the unlabelled similarity matrix matches
the key order of Locibase.json — confirmed from the authors’ code, not assumed.

Changed from v0. v0 named Kaptive, DefenseFinder/PADLOC and Pharokka/Prokka as the
platform. Only Kaptive was actually used, and its output is not available; PHANOTATE,
PhageRBPdetect and ESM-2 replace the rest. v0’s safeguard of tagging low-confidence
K-locus calls is the rule we had to abandon, and the similarity proxy replaces it.


================================
9 | Metadata and reproducibility
================================

Identifiers retained: strain ID, phage ID, block (A or B, derived), locus group at the
fixed threshold, the binary outcome, and the source file each column came from.

Not available, so recorded as absent: assay type, MOI, medium, plate, date, reader,
replicate number. None survive into the deposited CSV, so no technical covariate can be
modelled.

Files named in the authors’ code but never deposited — this is our FAIR finding, and it
is specific rather than a general complaint:

  File                                                   What it is
  ------------------------------------------------------ -------------------------
  serotypesValencia.csv                                  capsule type per strain
  klebsiella_phage_host_interactions.xlsx                block A on its own
  klebsiella_interactions_part2.xlsx                     block B on its own
  kaptive_results.json, kaptive_results_all_loci.fasta   raw typing output

A defect in the published code. logocv_results.py cannot run past its first threshold:
an inner loop overwrites the outer loop’s variable, and the second iteration raises
IndexError. This is the script that produces the published cross-validation curves.

Our repository: github.com/rosalindfranklin56/PhageHostLearn_reanalysis — frozen data
with an MD5 manifest, the join funnel as a CSV with every loss by cause, the quality
rule with its date, a decision log with alternatives considered, and a README with the
rerun steps. Tagged report-v1 for the cross-team rerun.

Seeds: recorded for every split and bootstrap.

AI use: declared in the repository README. Claude structured the repository and ran the
model reproduction, which is kept in ai_assisted/, separate from the team’s hand counts.
One thing it got wrong: it wrote a quality rule based on capsule-typing confidence that
this package cannot compute, and carried that framing into four further steps; our
instructor caught it and the rule was rewritten.

Changed from v0. v0 asked for a GitHub repository with the tables, the scripts and a
tagged version — we keep that and add the record of what the upstream deposit is
missing, which v0 could not have anticipated.


==================================
10 | Claims, validation and limits
==================================

Justified claim. This study could support a claim about how well phages can be ranked
for strains like these — 200 Klebsiella strains and 105 phages from one collection — but
could not establish that a top-ranked phage would treat an infection.

Planned analyses (fixed before results): baselines first, then the model, at four
grouping thresholds; the double-blocked split; the cross-collection split; precision and
recall at the top-5 operating point; intervals bootstrapped over strains.

Exploratory: none. Feature rankings are deliberately excluded.

Validation. Grouped cross-validation, then the strongest external test the files allow:
train on one collection, test on the other.

Alternative explanations this design cannot rule out:

1.  The ranking is explained by broad host range rather than strain specificity.
    Evidence that this one is live: the model’s score correlates 0.93 with a phage’s
    overall positive rate and only about 0.2 with the strain’s; one phage appears in the
    top five of all 30 in vitro isolates.
2.  Block, strain set and phage set are confounded, so the cross-collection drop cannot
    be attributed to any one of them.
3.  54% of the table was never tested, and not at random.

Limits.

-   The label records binding, not killing. This is the hard limit and it comes from the
    authors’ own methods.
-   69 of 200 strains have no confirmed interaction and cannot be scored at all.
-   The O-locus, an alternative receptor, is not modelled; pairs acting through it are
    missed by construction.
-   Anti-phage defence systems are not modelled in the training strains.
-   Our reproduction uses grouped 10-fold cross-validation and single-linkage grouping,
    both slightly stricter than the reference study’s; our numbers are therefore mildly
    conservative, and we say so rather than claiming an exact replication.

Changed from v0. v0’s justified claim spoke of “genomic receptor and defence-system
combinations”; defence systems are not in the package, so the claim is narrowed to
ranking. v0 listed high-MOI lysis from without as a limit — we keep it and promote it
from a limit to the defining property of the outcome, because it constrains what any
model on these data can claim.
