Yes.

Name: Maximum Weight Independent Set (MWIS) on a unicyclic graph — equivalently the MWIS / maximum-weight vertex packing problem specialized to a connected graph with exactly n vertices and n edges (a single cycle with trees attached). It is also closely related to the "House Robber" problems: House Robber II (cycle) combined with tree-DP for branches.

Exactly what is different in this version compared to the well-known ones
- Compared to MWIS on a tree:
  - A tree has n nodes and n−1 edges; this problem has n nodes and n edges, so the graph contains exactly one cycle. That single cycle is the only structural difference — the rest are trees attached to cycle vertices.
- Compared to House Robber / MWIS on a simple cycle (House Robber II):
  - A plain cycle has no attached subtrees; here every cycle vertex may have an entire tree attached, so you must combine tree DP for branches with a cyclic DP for the core cycle.
- Compared to the general MWIS problem on arbitrary graphs:
  - General MWIS is NP-hard, but this instance is polynomial-time solvable because the graph is unicyclic (special structure).
- Problem-specific input/constraint details (not conceptual differences but exact instance constraints):
  - Graph is connected and simple (no self-loops or parallel edges).
  - Exactly n edges are given (one cycle).
  - Node weights are positive integers up to 1e9 and n up to 2·10^5, so a linear/near-linear algorithm is required.
- Algorithmic implication:
  - You can prune leaves to isolate the cycle, run standard tree DP on the attached trees, and then solve a circular DP on the cycle (two cases to avoid selecting both ends), unlike pure tree DP where no such cycle handling is needed.