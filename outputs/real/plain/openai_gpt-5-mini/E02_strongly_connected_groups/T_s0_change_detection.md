Yes. This is the classic Strongly Connected Components (SCC) problem on a directed graph — typically solved with Tarjan's or Kosaraju's algorithm.

Exactly what is different in this statement compared to the usual/well-known SCC problem:
- None in the core task: it asks to partition the directed graph into SCCs (cities mutually reachable) and count them, which is exactly the standard SCC problem.
- Minor presentation details only:
  - Nodes are 1-based in the input (labels 1..n).
  - The required output is just the number of SCCs (some variants ask to list components, give a component id for each vertex, or compress the graph).
  - Constraints are explicit here: n, m ≤ 2·10^5 (affects choice of algorithm/implementation).