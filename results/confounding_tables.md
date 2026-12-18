# What travels together (Step 6)

Report §6 (quality rule, funnel); canvas field 5 (confounders). Every number below
was counted from `data/phage_host_interactions.csv` and the two index files.

## 1. The data are two batches, not one

Counting non-blank cells per strain splits the table cleanly in two. No strain
falls between the two values.

| Block | Strains | Phages each strain was tested against | Tested pairs before the join |
|---|---|---|---|
| A | 77 | 86 | 6,622 |
| B | 138 | 46 | 6,348 |
| Total | 215 | — | 12,970 |

After the join (200 strains with K-locus data, 105 phages with a genome):

| Block | Strains | Phages | Pairs | Positives | Positive rate |
|---|---|---|---|---|---|
| A | 62 | 59 | 3,658 | 180 | 4.92% |
| B | 138 | 46 | 6,348 | 153 | 2.41% |
| Total | 200 | 105 | 10,006 | 333 | 3.33% |

**Block and positive rate travel together.** Block A has roughly twice the
positive rate of block B. Any model trained on both learns the blocks as well as
the biology, and nothing in the deposited files names the block: it has to be
recovered from the count of tests per strain.

## 2. Every loss is in block A

| What was lost | Count | Block A | Block B |
|---|---|---|---|
| Strains without K-locus data | 15 | 15 | 0 |
| Phages without a genome | 27 | 27 | 0 |

The 15 strains: K2, K21, K23, K27, K28, K40, K45, K48, K52, K53, K67, K69, K70,
K71, K72. Their names are KL-type labels, not isolate codes, which is itself a
hint that they came from a different part of the collection.

Block B loses nothing at all. So the join does not shrink the data evenly: it
shrinks block A by 19% of its strains and leaves block B untouched. The positive
rate of block A moves from 4.71% before the join to 4.92% after it.

## 3. What this rules out and what it does not

The two blocks differ in strains, in which phages were used, and in the
laboratory run. These cannot be separated from each other with these files.
That is why a train-on-A / test-on-B comparison measures "another collection",
not "another strain" — it is the strongest external test available here, and
also the least specific about what causes the drop.

We therefore treat the block structure as a boundary on what this dataset can
answer rather than as a variable to adjust for: with strains, phages and
laboratory run confounded, no amount of modelling separates them. What survives
the confounding is a lower bound — the cross-collection drop is real, and any
claim that the model transfers to a new collection has to clear it.
