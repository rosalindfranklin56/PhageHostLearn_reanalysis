# Data inventory (Step 3)

One row per file. **Source:** Zenodo record 11061100, version v2, published
24 April 2024, DOI 10.5281/zenodo.11061100, licence CC BY 4.0. Course package
frozen `19 December 2026`. Feeds report §6.

**Level:** primary = instrument output; processed = after the authors' own
processing; derived = computed from other files.
**Flag:** OK / CAUTION / DO NOT USE.

## In this repository

| File | One row is... | Rows | Columns | Level | Flag | Reason / note |
|---|---|---|---|---|---|---|
| `phage_host_interactions.csv` | one strain, 132 phage columns | 215 | 133 | processed | CAUTION | cells hold `0.0`/`1.0`/blank; blank means not tested, never zero; 15,410 blanks |
| `strains_with_capsule_data.csv` | one strain with K-locus data | 200 | 1 | derived | OK | made for the course exercise, not part of the Zenodo record |
| `phages_with_genome.csv` | one phage with a genome | 105 | 1 | derived | OK | as above |
| `original_deposit/Locibase.json` | one strain, with its K-locus protein sequences | 200 | — | processed | OK | 3,880 proteins, mean 19.4 per strain, range 10-25; protein sequences only, no type names |
| `original_deposit/RBPbase.csv` | one predicted RBP of one phage | 274 | 5 | derived | CAUTION | `xgb_score` is the RBP detector's own output; must not be used as a feature |
| `original_deposit/all_loci_score_matrix.txt` | locus-vs-locus similarity | 200 | 200 | derived | CAUTION | **no row or column labels**; symmetric, diagonal 1.0; row *k* = *k*-th key of `Locibase.json` (confirmed from the authors' code) |
| `original_deposit/phages/*.fasta` | one phage genome | 105 files | — | primary | CAUTION | each written as one unwrapped line, so post-processed by an undocumented script; the file we checked (S13d, 46,281 bp) has no terminal repeats, so genome ends are unresolved |

## On Zenodo, used but not committed here

| File | Rows | Level | Flag | Reason / note |
|---|---|---|---|---|
| `esm2_embeddings_loci.csv` | 200 | derived | CAUTION | **already averaged per strain**; the per-protein vectors were not deposited, so host-side pooling cannot be changed without re-running ESM-2 |
| `esm2_embeddings_rbp.csv` | 274 | derived | OK | one vector per protein, so phage-side pooling can be changed |
| `esm2_embeddings_loci_invitro.csv` | 30 | derived | CAUTION | 30 rows, but the paper describes 28 clinical isolates |
| `Locibase_invitro.json` | 30 | processed | CAUTION | same count discrepancy |
| `klebsiella_genomes.zip` | 200 genomes | primary | CAUTION | 341 MB, over the GitHub limit; contains incomplete BLAST artefacts (`.ndb`, `.not`, `.ntf`, `.nto` without `.nhr`, `.nin`, `.nsq`) and a `.DS_Store` |

## Named in the authors' code, never deposited

`serotypesValencia.csv`, `klebsiella_phage_host_interactions.xlsx`,
`klebsiella_interactions_part2.xlsx`, `kaptive_results.json`,
`kaptive_results_all_loci.fasta`. See `docs/upstream_code_findings.md`.

## FAIR, one sentence per letter

**Findable.** Strong: the data carry a DOI (10.5281/zenodo.11061100) that is
versioned and dated, so the exact snapshot we used — v2, published 24 April 2024
— can be cited and retrieved unambiguously, and the paper links to it directly.

**Accessible.** Strong: the whole 356.9 MB record downloads over plain HTTP with
no registration, no request form and no embargo, and every file opens without
proprietary software.

**Interoperable.** Mixed: the formats themselves are open and standard (CSV, JSON,
FASTA), but the semantics are missing — `all_loci_score_matrix.txt` is a 200 × 200
grid of numbers with no row or column labels, no file carries a data dictionary,
and nothing states that the loci embeddings are already averaged per strain, so
each of these had to be inferred from the authors' code rather than from the
deposit.

**Reusable.** Weak where it matters most: the licence is CC BY 4.0, which permits
reuse with attribution, but the deposit is incomplete for its own stated purpose —
`serotypesValencia.csv`, the two per-block interaction spreadsheets and the raw
Kaptive output are all read by the published code and none were deposited, so the
published analysis cannot be re-run from this record alone.

**On personal data.** No file in the deposit describes a person: there are no
patient identifiers, no sample dates and no clinical metadata, only strain and
phage identifiers. The 28 clinical isolates of the in vitro validation originate
from hospital samples, so isolate provenance would be the one place to check, and
the deposit carries none of it.metadata is the one place to check.>`
