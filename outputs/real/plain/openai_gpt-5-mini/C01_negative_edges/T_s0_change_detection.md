Yes — this is the standard single-source shortest-paths problem with negative edges solved by the Bellman–Ford algorithm.

Exact differences between this statement and the canonical Bellman–Ford problem:
- The canonical problem usually asks for shortest paths from a source to all vertices and to detect/report negative cycles reachable from the source. This version:
  - Guarantees there is no negative-weight cycle in the graph (so no cycle-detection handling is required).
  - Only asks for the distance from city 1 to city n (a single target), not distances to all nodes.
- Output convention: this version asks to print -1 if city n is unreachable (canonical statements may use INF or other conventions).
- Bounds and types: here n ≤ 2000, m ≤ 5000 and edge weights can be as large as ±10^9 (so implementations must use 64-bit integers); canonical descriptions may give different bounds or not specify them.
- The graph is directed and edges may be zero in number (m = 0) — canonical variants can differ in these aspects.

Other than these differences, the solution approach is the same: Bellman–Ford (relax edges up to n−1 times) or any other single-source shortest-path algorithm that handles negative weights.