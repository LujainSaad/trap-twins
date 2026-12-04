Yes, this problem matches the well-known problem "Shortest Path in a Directed Acyclic Graph (DAG)" or more specifically, the "Single-Source Shortest Paths" problem in a weighted directed graph, which can be solved using Bellman-Ford algorithm or Dijkstra's algorithm with a priority queue.

However, the closest match is the "Bellman-Ford algorithm" problem, which is a modification of Dijkstra's algorithm that can handle negative weight edges.

Here's what's different in this version compared to the well-known Bellman-Ford algorithm problem:

1. **Guarantee of no negative cycles**: The problem statement guarantees that there are no cycles with a negative total time, which is a requirement for the Bellman-Ford algorithm to work correctly. In the standard Bellman-Ford problem, the algorithm itself detects and reports negative cycles.
2. **Specific start and end nodes**: The problem specifies that the start node is city 1 and the end node is city n, whereas the standard Bellman-Ford problem typically allows the start node to be any node in the graph.
3. **Output requirement**: The problem requires outputting -1 if the end node (city n) is unreachable, whereas the standard Bellman-Ford problem typically outputs the shortest distance to all reachable nodes.

These differences are minor and do not change the fundamental nature of the problem, which is still a shortest path problem in a weighted directed graph with negative weight edges.