Yes.

Names:
- The problem is the vertex-weight version of the "minimax (bottleneck) path" problem (also called minimax shortest path or bottleneck shortest path).
- It is essentially the same as LeetCode 778 "Swim in Rising Water".

Exactly what differs from the well-known versions:

1. LeetCode 778 ("Swim in Rising Water"):
   - LeetCode requires an n×n square grid; this problem allows an h×w rectangular grid.
   - LeetCode heights are a permutation of 0..n*n-1 (all distinct); here heights are arbitrary integers (0..1e9) and may repeat.
   - Typical LeetCode constraints are smaller; this statement allows h,w up to 500 (so up to 250k cells).

2. Classical bottleneck/minimax path formulation:
   - The classical graph problem is often stated with edge weights and asks to minimize the maximum edge weight along the path; this problem has weights on vertices (the path cost is the maximum vertex height). (This is not a big complication — vertex weights can be converted to edge weights, or handled directly.)
   - Movement is restricted to 4-neighbour grid steps (a grid-graph special case), whereas the general bottleneck problem is on arbitrary graphs.

Other than those differences (grid shape/size limits and the domain/uniqueness of heights, and vertex vs edge weights), the core objective and standard solutions (Dijkstra-like using max instead of sum, binary search + BFS, or Kruskal/union-find on sorted thresholds) are the same.