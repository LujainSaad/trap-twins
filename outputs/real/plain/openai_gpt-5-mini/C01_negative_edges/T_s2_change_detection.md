Yes. This is the classic single-source shortest-paths problem with possibly negative edge weights, normally solved by the Bellman–Ford algorithm.

Differences between this version and the usual/well-known formulation:
- Source and target are fixed: source = city 1 and we only need the distance to target = city n (the standard problem often asks distances to all vertices).
- The input guarantees there is no negative-weight cycle (the standard Bellman–Ford statement usually does not assume that and includes negative-cycle detection as part of the task).
- Output convention: print -1 if the target is unreachable (standard statements sometimes ask to print INF, or the full distance array, or to report negative cycles).
- Specific numeric bounds: n ≤ 2000, m ≤ 5000, and weights in [−10^9, 10^9] (the classic problem leaves bounds unspecified or varies by contest).
- Edges are directed (one-way roads) — the classic problem can be directed or undirected depending on variant (but Bellman–Ford is for directed graphs).

Everything else (finding minimum travel time allowing negative weights but no negative cycles) matches the well-known Bellman–Ford single-source shortest path problem.