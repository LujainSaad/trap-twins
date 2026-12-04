Yes. This is the classic "point update, range sum query" problem — usually called Range Sum Query (RSQ) or the Fenwick Tree / Binary Indexed Tree problem.

Differences in this version compared to the standard RSQ / BIT formulation:

- Very large n: here n ≤ 1e9, so you cannot allocate an array or a BIT of size n. (Standard statements typically give n small enough to allocate, e.g. ≤ 2e5 or similar.)
- Sparsity: because q ≤ 1e5, only O(q) distinct positions can be touched. This version is effectively a sparse RSQ problem and requires coordinate compression or a dynamic segment tree / map-based structure instead of a plain size-n BIT.
- Coordinate-compression detail: in the usual BIT you compute sum(r) − sum(l−1) using direct indices. With compression you only store indices for positions that were updated, so answering a range [l,r] requires mapping l and r to the first/last compressed indices inside the interval (binary search on the compressed positions), not just sum(r)−sum(l−1) on raw indices.
- Offline preprocessing required for compression: you must scan all queries first to collect updated positions for compression (though queries are still answered in original order). Standard BIT solutions often work fully online without that preprocessing.
- Minor/explicit constraints: updates are additions (not set), values can be negative, and the problem guarantees at least one query of the second kind. These are variants but not fundamentally different.