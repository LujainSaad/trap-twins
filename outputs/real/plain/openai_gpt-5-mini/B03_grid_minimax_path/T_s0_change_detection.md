Yes — this is a standard "minimax path" / "minimum bottleneck path" problem. A concrete well-known instance is LeetCode 778 "Swim in Rising Water" (equivalently: "find a path that minimizes the maximum vertex height encountered").

Differences of this version vs the common/LeetCode formulation (exactly):

- Input value domain: here each g[r][c] is any integer 0..10^9. In LeetCode 778 the grid is an n×n permutation of 0..n^2−1 (all values distinct and bounded by n^2−1).
- Grid size / shape: this version allows an h×w rectangular grid with h,w ≤ 500. LeetCode 778 uses an n×n grid and typical constraints are much smaller (e.g. n ≤ 50).
- Uniqueness: this version does not require values to be distinct; LeetCode 778 requires all values distinct (a permutation).
- Statement framing: this problem explicitly states the cost is the maximum vertex height along the path (including start and end). Some related variants (e.g. "Path With Minimum Effort" or other formulations) define edge costs (absolute differences) instead of vertex heights — those are different problems.
- Constraints / scale: larger bounds here (h,w up to 500 and heights up to 1e9) so complexity considerations may differ, but algorithmic solutions (binary search + BFS/DFS, Dijkstra on max-edge, or Kruskal/union-find on sorted vertices) remain applicable.

(Algorithmically the core problem is the same: minimize the maximum height you must step on to connect start to goal.)