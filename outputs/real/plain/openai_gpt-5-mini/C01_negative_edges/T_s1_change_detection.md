Yes — this is the standard single-source shortest-paths problem with negative edge weights, typically solved by the Bellman–Ford algorithm (often called the "Bellman–Ford shortest paths" problem).

Differences in this version compared to the canonical Bellman–Ford problem (as usually stated):

- The instance explicitly guarantees that there are no negative-weight cycles anywhere in the graph (canonical statements often allow them and ask you to detect/report them).
- You are asked only for the shortest distance from node 1 to node n (not distances to all nodes).
- If node n is unreachable you must print -1 (canonical versions usually output ∞ or indicate unreachable; exact required output differs).
- Input ranges/constraints: n ≤ 2000, m ≤ 5000, weights wi in [−1e9, 1e9] — these bounds are part of this specific problem instance.
- The graph is directed (the canonical problem can be stated for directed graphs, but some variants discuss undirected graphs).
- No requirement to output the actual path, only the minimum travel time.

Flavor differences: the statement uses a story (“roads” and “time zones”) but that does not change the underlying algorithmic problem.