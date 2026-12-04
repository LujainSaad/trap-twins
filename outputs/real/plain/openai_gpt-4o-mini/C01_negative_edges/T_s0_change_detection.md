Yes, this problem is a variant of the **Single Source Shortest Path (SSSP)** problem, which is a well-known problem in graph theory. Specifically, it resembles the **Bellman-Ford algorithm** application for finding the shortest path in a directed graph that may contain edges with negative weights.

### Differences from the Standard Single Source Shortest Path Problem:

1. **Directed Graph**: 
   - The problem explicitly states that the roads are one-way, meaning the graph is directed. While the Bellman-Ford algorithm can handle directed graphs, many introductory SSSP problems may deal with undirected graphs.

2. **Negative Weights**:
   - The problem allows for negative weights on the edges (travel times can be negative). While the Bellman-Ford algorithm is designed to handle negative weights, many standard SSSP problems assume non-negative weights. This adds complexity, as negative weights can lead to different path dynamics.

3. **Guaranteed No Negative Cycles**:
   - The problem guarantees that there are no cycles with a negative total time. This is a crucial aspect because it ensures that the algorithm will terminate correctly and that the shortest path can be determined without the risk of infinite loops. In contrast, some SSSP problems may not guarantee this, and the presence of negative cycles would require additional handling.

4. **Specific Source and Target**:
   - The problem specifically asks for the shortest path from city 1 to city n. In many SSSP problems, the goal is to find the shortest path from a single source to all other vertices, or it may not specify a particular target vertex.

5. **Input Constraints**:
   - The problem has specific constraints on the number of cities (2 ≤ n ≤ 2000) and roads (0 ≤ m ≤ 5000), which may differ from other SSSP problems that can have different ranges or additional constraints.

Overall, while the problem is fundamentally about finding the shortest path in a graph, the specific conditions and constraints make it a unique variant of the standard SSSP problem.