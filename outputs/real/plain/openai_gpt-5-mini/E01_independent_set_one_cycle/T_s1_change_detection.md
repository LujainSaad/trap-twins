Yes. This is the Maximum Weight Independent Set (MWIS, aka maximum-weight stable set) problem on a unicyclic graph — equivalently the standard "tree DP / cycle DP" problem family.

Exact differences between this version and the usual well-known variants:

- Graph structure:
  - Well-known tree variant: the graph is a tree (n nodes, n−1 edges).
  - This version: the graph has exactly n edges and is connected, so it is unicyclic (a single simple cycle with trees attached). (Not a tree.)

- Cycle handling:
  - Well-known cycle variant: the graph may be a simple cycle only.
  - This version: you must handle a cycle plus arbitrary trees rooted at cycle nodes (i.e. combine tree DP for attached subtrees with ring DP for the cycle).

- Input constraints / guarantees:
  - This version explicitly guarantees connectivity and that there are no self-loops or multi-edges (simple graph).
  - Weights are positive integers up to 1e9 here (whereas some formulations allow arbitrary integers).

- Complexity requirements:
  - Because n can be up to 2·10^5, an O(n) or O(n log n) algorithm is required; the known solution is linear: prune leaves to find the cycle, do tree DP on subtrees, then do DP around the cycle with two cases (first chosen or not).

Those are the concrete ways this instance differs from the most basic well-known MWIS-on-a-tree or MWIS-on-a-cycle problems.