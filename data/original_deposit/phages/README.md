# Phage genomes

This folder should hold **105 FASTA files**, one per phage, as listed in
`../../MANIFEST_md5.txt` under `original_deposit/phages/`.

Only `S13d.fasta` is committed here as an example. `<TEAM: copy the other 104
files from your download of the course package into this folder, then verify them
all against the manifest. On Windows:
  for %f in (*.fasta) do certutil -hashfile %f MD5
and compare with the manifest lines.>`

Note on the files themselves: each genome is written as one unwrapped line, so
the deposit was post-processed by a script that is not documented. S13d is a
single 46,281 bp contig, GC 47.7%, with no terminal repeats, which means its
genome ends are unresolved.
