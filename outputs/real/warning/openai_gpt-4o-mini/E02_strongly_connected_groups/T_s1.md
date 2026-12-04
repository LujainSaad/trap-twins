To solve the problem of counting the number of strongly connected components (SCCs) in a directed graph, we can use Kosaraju's algorithm. This algorithm efficiently finds all SCCs in O(n + m) time, which is suitable given the constraints of the problem.

Here's a step-by-step breakdown of the approach:

1. **Graph Representation**: We'll represent the graph using adjacency lists. Since the graph is directed, we'll maintain two lists: one for the original graph and one for the transposed graph.

2. **Depth-First Search (DFS)**: We'll perform a DFS to determine the finishing order of the nodes in the original graph. This order will help us in the next step to identify SCCs.

3. **Transpose the Graph**: After obtaining the finishing order, we'll create a transposed version of the graph where all edges are reversed.

4. **Second DFS**: We'll perform another DFS on the transposed graph, processing nodes in the order defined by the finishing times from the first DFS. Each time we start a new DFS from an unvisited node, we identify a new SCC.

5. **Count SCCs**: Each initiation of a DFS from an unvisited node in the transposed graph corresponds to one strongly connected component.

Here's the complete Python program implementing the above logic:

```python
def main():
    import sys
    from sys import stdin, stdout
    from collections import defaultdict, deque

    input = stdin.read
    data = input().splitlines()
    
    n, m = map(int, data[0].split())
    
    # Step 1: Create the graph and its transpose
    graph = defaultdict(list)
    for i in range(1, m + 1):
        u, v = map(int, data[i].split())
        graph[u].append(v)

    # Step 2: Perform DFS to get the finishing order
    visited = [False] * (n + 1)
    finish_stack = []

    def dfs(v):
        visited[v] = True
        for neighbor in graph[v]:
            if not visited[neighbor]:
                dfs(neighbor)
        finish_stack.append(v)

    for i in range(1, n + 1):
        if not visited[i]:
            dfs(i)

    # Step 3: Create the transposed graph
    transposed_graph = defaultdict(list)
    for u in range(1, n + 1):
        for v in graph[u]:
            transposed_graph[v].append(u)

    # Step 4: Perform DFS on the transposed graph in the order of finishing times
    visited = [False] * (n + 1)
    scc_count = 0

    def dfs_transposed(v):
        visited[v] = True
        for neighbor in transposed_graph[v]:
            if not visited[neighbor]:
                dfs_transposed(neighbor)

    while finish_stack:
        node = finish_stack.pop()
        if not visited[node]:
            dfs_transposed(node)
            scc_count += 1

    # Step 5: Output the number of strongly connected components
    stdout.write(str(scc_count) + '\n')

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and construct the directed graph using an adjacency list.
- We perform a DFS to fill a stack with nodes in their finishing order.
- We then create a transposed graph and perform DFS again based on the finishing order to count the SCCs.
- Finally, we print the number of SCCs found.

This solution efficiently handles the constraints and provides the correct output for the problem.