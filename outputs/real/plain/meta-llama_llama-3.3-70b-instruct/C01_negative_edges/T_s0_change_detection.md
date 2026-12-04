Yes, this problem matches the well-known problem of finding the shortest path in a weighted directed graph, specifically the **Single-Source Shortest Paths** problem, which is often solved using the **Bellman-Ford algorithm**.

Here's what's different in this version compared to the well-known one:

1. **Specific source and sink nodes**: In the classic problem, the source node can be any node, and the goal is to find the shortest path to all other nodes. In this version, the source node is fixed as city 1 (node 0), and the goal is to find the shortest path to city n (node n-1).
2. **No negative cycles guarantee**: The problem statement guarantees that there are no cycles with a negative total time, which is a common assumption in the Bellman-Ford algorithm. However, in the classic problem, the algorithm can detect negative cycles, whereas in this version, it's assumed that they don't exist.
3. **Output format**: The classic problem typically asks for the shortest distances to all nodes, whereas this version only asks for the shortest distance to city n (node n-1). If the city n is unreachable, the output should be -1.
4. **Input format**: The input format is specific to this problem, with the number of cities and roads given on the first line, followed by the road descriptions. In the classic problem, the input format can vary.