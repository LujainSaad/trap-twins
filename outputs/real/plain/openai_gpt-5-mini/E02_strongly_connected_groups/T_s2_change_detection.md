Yes — this is the classic "Strongly Connected Components" (SCC) problem (solvable by Kosaraju's or Tarjan's algorithm).

Exact differences in this version compared to the usual statement:
- Terminology: SCCs are called "groups" here.
- Output requirement: you only need to print the number of SCCs (count), not the actual components or their vertices.
- Input indexing and limits: nodes are 1-based and the constraints are n, m ≤ 2·10^5 (implementation detail; many textbook statements leave bounds unspecified or different).
- The problem statement allows arbitrary directed edges (including self-loops and multiple edges); these are permitted but do not change the SCC concept.

Otherwise the problem is the standard SCC problem on a directed graph.