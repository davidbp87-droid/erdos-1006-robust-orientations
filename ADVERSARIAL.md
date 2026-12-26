# Adversarial self-audit — #1006

Objections considered (self-audit; no independent reviewer):

1. **Pruning could discard robust orientations.** An arc a->b is
   rejected only if b already reaches a (any completion has a directed
   cycle), a already reaches b by assigned arcs (a->b is dependent in
   every completion, since assigned arcs never change), or it completes
   an alternate path for an earlier arc x->y (x reaches a and b reaches
   y by assigned arcs; then x..a->b..y is a directed x..y path not using
   x->y — it cannot use x->y, for that would give b reaching a, already
   excluded). Conversely a leaf has no directed cycle and no dependent
   arc: dependence of x->y would appear at the moment the last arc of
   an alternate x..y path is assigned, and that assignment is pruned.
   So leaves = robust orientations exactly.
2. **Counting convention.** Vertices are labelled as constructed;
   orientations differing by a graph automorphism count separately.
   Stated in README.
3. **Graph identities.** GP(n,k) and Heawood are defined explicitly in
   code; the verifier rebuilds them independently in Python and checks
   girth from the edge list, so a misnamed graph would still have its
   stated n/m/girth/count for the constructed graph.
4. **Large counts single-implementation.** GP(7,2) and larger are not
   recounted by the Python verifier (only witnesses checked). The
   backtracker is validated against brute force on C5–C10 and Petersen.
   This is the main residual risk; counts for the largest graphs should
   be read as solver-trusted beyond the witness existence.
5. **Novelty.** Fully orientable graphs / cover graphs are classical;
   only the exact counts are presented, with no priority claim.
