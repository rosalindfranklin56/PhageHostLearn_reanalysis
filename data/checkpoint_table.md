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
| Negatives (`0.0`) | 12,505 | 12,505 |Yes | |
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

We keep the 10,006 pairs whose strain has K-locus data and whose phage has a
genome. A pair missing features on either side cannot be scored at all, so
imputing it would mean inventing a bacterium or a phage.

The cost is 2,964 tested pairs carrying 132 confirmed interactions — 22.9% of the
measurements that exist. That loss is not spread evenly: all 15 dropped strains
and all 27 dropped phages belong to block A, so the join shrinks one half of the
experiment and leaves the other untouched. We report the funnel rather than only
the final number, so a reader can see what the choice cost.

## What worries us about this dataset

**More than half of it was never measured.** 15,410 of the 28,380 cells are
blank, and the blocked design decided which pairs were tested. The missingness is
therefore not random, and a blank cell must never be read as a zero.

**It is two experiments, not one.** Counting tests per strain splits the table
cleanly into 86-phage and 46-phage halves. The two halves differ twofold in
positive rate (4.92% against 2.41%), and nothing in the deposited files names the
block — we had to recover it by counting.

**The label is narrower than it looks.** A positive is a visible spot at a single
1:10 dilution. The authors state this reflects the initial receptor interaction
and not necessarily productive replication, so the data cannot speak to whether a
phage would actually kill the strain.

**Capsule type is absent and has to be approximated.** There is no strain-to-KL-type
column and no typing output, so we group strains by locus similarity instead. The
similarity matrix carries no row or column labels, which means its row order is an
assumption we had to verify elsewhere.

**A third of the strains can never be scored.** 69 of the 200 have no confirmed
interaction at all, so any ranking metric has a denominator of 131, not 200.
positive at all and can never be scored.>`
