Yes, this problem closely matches the well-known **Single Source Shortest Path** problem, which is a classic problem in graph theory. Specifically, it resembles the **Bellman-Ford algorithm** application for finding the shortest paths from a single source vertex to all other vertices in a graph that may contain edges with negative weights.

### Differences in This Version Compared to the Well-Known Problem:

1. **Directed Graph**: The problem explicitly states that the roads are one-way, meaning the graph is directed. While the Bellman-Ford algorithm can handle directed graphs, many introductory problems may focus on undirected graphs.

2. **Negative Weights**: The problem allows for edges with negative weights (time can be negative), which is a characteristic that the Bellman-Ford algorithm can handle but is not always present in simpler shortest path problems. Many introductory problems either do not include negative weights or assume all weights are non-negative.

3. **Guaranteed No Negative Cycles**: The problem guarantees that there are no cycles of roads with a negative total time. This is a crucial condition that allows the Bellman-Ford algorithm to work correctly without the risk of infinite loops or incorrect results due to negative cycles. In some variations of the shortest path problem, the presence of negative cycles complicates the solution.

4. **Specific Input/Output Requirements**: The problem specifies the format of input and output, requiring the program to read from standard input and print to standard output. This is common in competitive programming but may not be emphasized in theoretical discussions of the shortest path problem.

5. **Specific Cities**: The problem specifically asks for the shortest path from city 1 to city n, rather than from a source to all vertices or from one vertex to another in general. This adds a layer of specificity to the problem.

Overall, while the core concept of finding the shortest path is the same, the constraints and requirements of this problem introduce unique considerations that differentiate it from more general or simpler versions of the shortest path problem.