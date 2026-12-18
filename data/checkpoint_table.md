# Data audit and checkpoint table (Step 2)

Feeds report §6 (data audit). "Expected" is from the project guide. "Our number"
is what the team counted by hand in a spreadsheet.

## Checkpoint table

| Check | Expected | Our number | Match? | If different, what we think happened |
|---|---|---|---|---|
| Strains (rows) | 215 | 215 |Yes | |
| Phages (columns) | 132 | 132 |Yes | |
| Cells in the table | 28,380 | 28,380 |Yes | |
| Positives (`1.0`) | 465 | 465 |Yes | |
| Negatives (`0.0`) | 12,505 | 12,505 Yes| | |
| Blank (not tested) | 15,410 | 15,410 |Yes | |
| Tested pairs | 12,970 | 12,970 |Yes | |
| Strains with K-locus data | 200 | 200 |Yes | |
| Phages with a genome | 105 | 105 |Yes | |
| Pairs after the join | 10,006 | 10,006 |Yes | |
| Positives after the join | 333 | 333 |Yes | |
| Positive rate after the join | 3.33% | 3.33% |Yes | |
| K-locus proteins in `Locibase.json` | | 3,880 | | |
| Rows in `RBPbase.csv` | | 274 | | |



## The trap in this file

The cells hold `0.0` and `1.0`, not `0` and `1`. `COUNTIF(range,"1")` returns no
matches. Count with the number `1`, or with the text `"1.0"`.

## Dataset choice

**What we work with:** the whole package; there is one interaction table, so
there is no choice of cohort to make. The real choice is **which pairs become the
analysis set**, and that is the join in `results/funnel.csv`.

`<TEAM: one short paragraph on why the 10,006-pair set is the right analysis set
and what it costs.>`

## What worries us about this dataset

`<TEAM: write this in your own words. The material is: 54% of the table was never
tested and the blocked design decided what was tested, so the missingness is not
random; the two blocks differ in positive rate (4.92% against 2.41%) and every
dropped strain and phage is in block A; the label is a visible spot at one
dilution, which the authors say reflects initial binding and not productive
replication; there is no KL-type column, so capsule type has to be approximated
by locus similarity; the similarity matrix carries no labels; 69 strains have no
positive at all and can never be scored.>`
