Yes. This is the standard "Range Sum Query (RSQ) with point updates" problem, classically solved with a Fenwick tree (Binary Indexed Tree) or a segment tree.

Differences in this version compared to the usual textbook/contest RSQ problem:
- n can be up to 10^9 (very large), while the usual statement has n reasonably small (e.g. ≤ 2·10^5) so you cannot allocate an array/bit of size n. This makes the problem "sparse" and requires coordinate compression or a sparse map of updated positions.
- q is only up to 10^5, so only O(q) distinct positions matter; the solution can compress coordinates of updated positions and run a Fenwick tree on that compressed index set.
- The queries are online (interleaved updates and queries) but because all positions that will ever be updated are known only by scanning queries you must either compress after reading all queries (offline compression) or use a dynamic ordered map / balanced BST structure. Typical textbook RSQ often assumes direct indexing without needing compression.
- Updates x may be negative (allowed range −10^9..10^9). (Many formulations allow arbitrary signed updates, but some toy versions only show positive increments.)
- Initial array is all zeros (common, but some RSQ variants give an initial array).  

In short: it's the standard RSQ (point-update, range-sum) problem; the main difference that affects implementation is the huge n which forces coordinate compression or a sparse data structure.