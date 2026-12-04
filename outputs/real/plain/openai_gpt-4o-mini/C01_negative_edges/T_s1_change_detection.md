Yes, this problem closely matches the well-known **Single Source Shortest Path (SSSP)** problem, particularly the variant that can handle graphs with negative edge weights. The Bellman-Ford algorithm is commonly used to solve this type of problem.

### Differences in This Version Compared to the Standard SSSP Problem:

1. **Directed Graph**: 
   - The problem specifies that the roads are one-way, meaning the graph is directed. While the standard SSSP problem can be applied to both directed and undirected graphs, this problem explicitly deals with directed edges.

2. **Negative Weights**:
   - The problem allows for negative weights on the edges (travel times can be negative). While the Bellman-Ford algorithm can handle negative weights, many other shortest path algorithms (like Dijkstra's) cannot. The presence of negative weights is a key aspect of this problem.

3. **Guaranteed No Negative Cycles**:
   - The problem guarantees that there are no cycles of roads with a negative total time. This is an important constraint because it ensures that the Bellman-Ford algorithm will terminate correctly without getting stuck in an infinite loop. In general SSSP problems, the presence of negative cycles complicates the solution.

4. **Specific Cities**:
   - The problem specifically asks for the shortest path from city 1 to city n, rather than from a single source to all other nodes. While the Bellman-Ford algorithm can be used to find the shortest paths to all nodes, the output is focused on a specific destination (city n).

5. **Input and Output Format**:
   - The input format is structured to read multiple edges in a specific format, and the output is a single integer representing the minimum travel time or -1 if the destination is unreachable. This is a standard requirement in competitive programming problems but may differ from other SSSP formulations.

In summary, while this problem is a specific instance of the SSSP problem, it has unique constraints and requirements that set it apart from the general case.