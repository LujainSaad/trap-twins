To solve the problem of counting the number of strongly connected components (SCCs) in a directed graph, we can use Kosaraju's algorithm. This algorithm efficiently identifies SCCs in O(n + m) time, which is suitable given the constraints of the problem.

Here's a step-by-step breakdown of the approach:

1. **Graph Representation**: We'll represent the graph using an adjacency list. Since the graph is directed, each edge will be stored in the direction specified.

2. **First DFS Pass**: Perform a depth-first search (DFS) on the original graph to determine the finishing order of the nodes. This will help us later when we process the transposed graph.

3. **Transpose the Graph**: Create a transposed version of the graph where all the edges are reversed.

4. **Second DFS Pass**: Using the finishing order obtained from the first DFS, perform a DFS on the transposed graph. Each time we initiate a DFS from an unvisited node, we identify a new strongly connected component.

5. **Count Components**: Each initiation of a DFS on the transposed graph corresponds to finding a new SCC.

Now, let's implement this in Python:

```python
def main():
    import sys
    from sys import stdin, stdout
    from collections import defaultdict, deque

    input = stdin.read
    data = input().splitlines()
    
    n, m = map(int, data[0].split())
    
    # Step 1: Build the graph
    graph = defaultdict(list)
    for i in range(1, m + 1):
        u, v = map(int, data[i].split())
        graph[u].append(v)
    
    # Step 2: First DFS to get finishing order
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

    # Step 3: Transpose the graph
    transposed_graph = defaultdict(list)
    for u in range(1, n + 1):
        for v in graph[u]:
            transposed_graph[v].append(u)

    # Step 4: Second DFS on transposed graph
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
- We perform the first DFS to fill a stack with nodes in their finishing order.
- We then create a transposed graph where all edges are reversed.
- We perform a second DFS using the finishing order from the stack to count the number of SCCs.
- Finally, we print the count of SCCs.

This implementation is efficient and adheres to the constraints provided in the problem statement.