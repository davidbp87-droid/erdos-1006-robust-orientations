# Erdős #1006 — exact counts of robust orientations of girth>=5 graphs

## Problem and status

Erdős problem #1006 (Ore's question): if G has girth > 4, can its edges
always be directed so that there is no directed cycle and reversing any
single edge also creates no directed cycle? Such an orientation is
called *robust* here; West (1995) calls a graph admitting one *fully
orientable*, and an edge whose reversal creates a directed cycle
*dependent*, so robust = acyclic with every edge independent.

The general question is **false**: Nešetřil–Rödl (1978) constructed, for
every g, a graph of girth g with no robust orientation. This package is
a finite exact census only; it does not claim a complete solution
(the problem is already disproved in general) or any prize.

## Result

Exact numbers of robust orientations (labelled vertices, orientations
counted individually), computed by backtracking over edges with
reachability pruning (`code/count_robust.cpp`, full table with a
witness orientation per graph in `data/results.csv`):

| graph | vertices | edges | girth | robust orientations |
|---|---|---|---|---|
| C5 | 5 | 5 | 5 | 20 |
| C6 | 6 | 6 | 6 | 50 |
| C7 | 7 | 7 | 7 | 112 |
| C8 | 8 | 8 | 8 | 238 |
| C9 | 9 | 9 | 9 | 492 |
| C10 | 10 | 10 | 10 | 1002 |
| C11 | 11 | 11 | 11 | 2024 |
| C12 | 12 | 12 | 12 | 4070 |
| Petersen GP(5,2) | 10 | 15 | 5 | 1320 |
| GP(7,2) | 14 | 21 | 5 | 56168 |
| Heawood | 14 | 21 | 6 | 113234 |
| Möbius–Kantor GP(8,3) | 16 | 24 | 6 | 762446 |
| GP(9,2) | 18 | 27 | 5 | 1739964 |
| Dodecahedron GP(10,2) | 20 | 30 | 5 | 5137920 |
| Desargues GP(10,3) | 20 | 30 | 6 | 33078974 |

For the cycles C_n the count is the closed form 2^n - 2n - 2
(OEIS A052515; reviewer note, 2026-12-27), matching the C5--C12 rows
above; the cycle rows are therefore not new data. GP(n,k) is the
generalised Petersen graph. Heawood is the 14-cycle
with chords i–(i+5) for odd i. In particular every graph in the table
is fully orientable, with the stated exact count.

## Method and verification

`code/count_robust.cpp` assigns edge directions one at a time,
maintaining directed reachability, and prunes a partial orientation
exactly when the new arc closes a directed cycle, is already dependent
(an earlier directed path joins its ends), or completes an alternate
directed path making an earlier arc dependent. Leaves are therefore
exactly the robust orientations. See ADVERSARIAL.md for the pruning
argument and its limits.

`python3 code/verify.py` (stdlib only, run from the package root)
independently: recounts by brute force over all orientations for
C5–C10 and Petersen; checks every witness in the table (edge set,
acyclicity, every edge independent, girth); and runs negative controls
(missing/extra arc, directed cycle) that must be rejected. The larger
counts (GP(7,2) and up) rest on the C++ backtracker plus witness
checks; no second full recount is included in this package. (Reviewer
note, 2026-12-27: the reviewer's own brute force over all orientations
reproduced all 15 counts.)

Reproduce the table: `g++ -O2 -std=c++17 -o count_robust
code/count_robust.cpp && ./count_robust` (the Desargues row dominates
the running time).

## Novelty check (2026-12-26, before computing)

West (1995) already notes Petersen is fully orientable; existence for
these graphs is not claimed as new. Searches on 2026-12-26 of OEIS (by
the count values and by description; no matching sequence/b-file/Links
located), Zenodo/DataCite (no record for #1006 located), and
erdosproblemaday December 2026 claims (none for #1006 located) found
no table of these counts. Negative searches are not a priority proof;
the counts may exist in the literature under other terminology
(e.g. cover-graph orientations / Hasse diagrams of posets).
