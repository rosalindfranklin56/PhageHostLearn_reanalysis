P2 data package: PhageHostLearn (Boeckaerts et al., Nature Communications 15:4355, 2024). Data: Zenodo record 11061100, licence CC BY 4.0 (attribution required).

phage_host_interactions.csv     The strain-by-phage table (215 strains x 132 phages). A cell is 1 (clear spot), 0 (no spot) or empty (not tested).
strains_with_capsule_data.csv   The 200 strains for which capsule (K-locus) data exist (names listed from Locibase.json).
phages_with_genome.csv          The 105 phages with a genome sequence (names listed from the phage genome folder).
original_deposit/               Files of the Zenodo record, unchanged:
   Locibase.json                capsule-locus protein sequences, one entry per strain
   RBPbase.csv                  predicted receptor-binding proteins with a score
   all_loci_score_matrix.txt    locus similarity scores
   phages/                      one genome FASTA file per phage (105)
Use the first three files for the join exercise (README of the guide, section 5.4). Check your copies with MANIFEST_md5.txt.
