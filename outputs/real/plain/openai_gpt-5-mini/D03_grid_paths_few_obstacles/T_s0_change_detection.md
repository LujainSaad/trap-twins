Yes. This is the standard "count lattice paths avoiding forbidden points" problem, commonly called "Blocked Grid" (a classic AtCoder problem variant).  

Exactly how this version differs from the usual canonical statement:
- This version uses modulo 10^9+7 (some variants use other moduli).
- The grid coordinates are 1-based and it's guaranteed that (1,1) and (h,w) are never blocked.
- Constraints: h,w ≤ 100000 and k ≤ 2000 (the typical solution exploits k being small; other versions might allow different limits or larger k).
- Input gives up to k distinct blocked cells in arbitrary order (you must sort them); some statements may present blocked cells pre-sorted or with different bounds.
- Moves allowed are exactly one cell down or one cell right (the standard restriction; some generalizations allow other moves).

Functionally, though, this instance is the canonical version solved by precomputing factorials and using DP over the sorted blocked points to subtract paths that go through earlier blocked cells.