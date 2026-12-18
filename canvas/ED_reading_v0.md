# Design canvas v0 (as handed to us, unchanged)

| Question | What to write |
|---|---|
| Material | What biological material is sampled, from what, when, and how it is stored. For example, a bacterial isolate from a frozen stock, or whole blood at ICU admission |
| Technology | Platform and chemistry (Illumina, Ion Torrent, Nanopore, PacBio, microarray), read type and length, single- or paired-end |
| Library and depth | Library preparation; target depth (genomes) or reads per sample (RNA-seq); why this amount |
| Why this technology | What the question needs from it, and what this chemistry cannot do. Examples: short reads break at repeats and on plasmids; a microarray measures only the genes it has probes for |
| Phenotype assay | Method, standard and replication: broth microdilution with a stated breakpoint standard; spot test or efficiency of plating in triplicate; outcome definition and time window |
| Files obtained | The file types this step produces (FASTQ, FASTA, CEL, count matrix, MIC table, record extract) and their approximate size |
| Public data | If someone else generated the data, which of the above is stated in their records, which is "not stated", and whether it is good enough for your question |
