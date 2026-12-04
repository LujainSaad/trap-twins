Yes. This is the Maximum Weight Independent Set (MWIS) / Maximum Weight Stable Set problem on a graph that is a connected unicyclic graph (one simple cycle with trees attached).

Exactly how this version differs from common well-known variants:

- From "MWIS on a tree" (the standard tree DP): differs in that the graph is not a tree — there is exactly one cycle (number of edges = n). You must handle that cycle in addition to the tree DP on the hanging branches.

- From "MWIS on a cycle" (a.k.a. House Robber II): differs in that each cycle vertex may have an arbitrary tree (subtree) attached; those subtrees must be solved by tree DP and their contributions folded into the cycle DP.

- From general MWIS on arbitrary graphs: differs in being a restricted special case (unicyclic), which makes the problem polynomial-time solvable; general MWIS is NP-hard.

- Input/constraints specifics (differences from toy statements): n up to 2·10^5, weights up to 10^9, simple undirected graph with exactly n edges and connected (so the unicyclic structure is guaranteed).