Yes, this problem matches the well-known problem of finding "Strongly Connected Components" (SCCs) in a directed graph.

The differences between this version and the well-known one are:

1. **Simplified output**: In the standard SCC problem, the task is to find and list all strongly connected components, whereas in this version, the task is to simply count the number of groups (i.e., SCCs).
2. **No need to list components**: Unlike the standard SCC problem, this version does not require listing the nodes that belong to each strongly connected component.
3. **No need to handle disconnected graphs explicitly**: While the standard SCC problem can involve handling disconnected graphs, this version implies that the graph may be disconnected, but the focus is on counting the number of strongly connected components, which inherently handles disconnected graphs.

The algorithm used to solve this problem is typically based on Tarjan's algorithm or Kosaraju's algorithm, which are both used to find strongly connected components in a directed graph. However, the provided code does not implement these algorithms correctly, as it only performs a depth-first search (DFS) in one direction and does not properly handle the reverse graph to find strongly connected components. A correct implementation would involve using one of these algorithms to find the SCCs.