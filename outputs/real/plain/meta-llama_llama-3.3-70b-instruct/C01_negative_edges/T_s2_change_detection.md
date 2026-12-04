Yes, this problem matches the well-known problem "Shortest Path in a Directed Acyclic Graph (DAG)" or more specifically, the "Single-Source Shortest Paths" problem in a weighted directed graph, which can be solved using Dijkstra's algorithm or Bellman-Ford algorithm.

Here's what's different in this version compared to the well-known one:

1. **No negative cycles guarantee**: The problem statement explicitly guarantees that there are no cycles of roads with a negative total time, which is a common assumption in many shortest path problems. However, in the standard version of the problem, this guarantee is not always provided, and the algorithm needs to detect and handle negative cycles.
2. **Specific start and end nodes**: The problem specifies that the start node is city 1 and the end node is city n, whereas in the standard version, the start node is often arbitrary or specified as part of the input.
3. **No requirement to find shortest paths to all nodes**: The problem only asks for the shortest path from city 1 to city n, whereas in the standard version, the goal is often to find the shortest paths from the start node to all other nodes in the graph.
4. **Input format**: The input format is specific to this problem, with the number of cities and roads provided on the first line, followed by the road descriptions. In the standard version, the input format may vary.

Overall, while the problem is similar to the well-known shortest path problem, the specific constraints and requirements make it a slightly modified version.