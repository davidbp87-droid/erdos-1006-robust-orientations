# Submission — Erdős problem #1006

Finite exact census for Erdős problem #1006 (robust orientations of
girth>4 graphs; the general question was disproved by Nešetřil–Rödl
1978, so this is a partial computational result, not a solution).

Exact numbers of robust orientations (acyclic, every edge independent;
labelled vertices): C5–C12: 20, 50, 112, 238, 492, 1002, 2024, 4070;
Petersen GP(5,2): 1320; GP(7,2): 56168; Heawood: 113234;
Möbius–Kantor GP(8,3): 762446; GP(9,2): 1739964;
dodecahedron GP(10,2): 5137920; Desargues GP(10,3): 33078974.
Witness orientations and code are in the repository; an independent
stdlib verifier recounts C5–C10 and Petersen by brute force and checks
all witnesses, girths and negative controls. Novelty searches
2026-12-26 (OEIS values/description incl. b-files/Links, Zenodo,
DataCite, erdosproblemaday Dec-2026 claims) located no such table;
West (1995) already knew Petersen is fully orientable, and no priority
claim is made.

## Authorship and disclosure

- Submitted by: David Balsa <davidbp87@gmail.com>
- Consent to publish: yes.
- AI disclosure: this work was carried out with Muse (Meta) Spark 1.3.
  David Balsa authorized the work and did not personally check the mathematics.
- Peer review: none. This is an unrefereed computational partial result;
  it does not claim a complete solution of the problem or any prize.

Repository: https://github.com/davidbp87-droid/erdos-1006-robust-orientations
