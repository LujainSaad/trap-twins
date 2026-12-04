To solve the problem of counting the number of strongly connected components (SCCs) in a directed graph, we can use Kosaraju's algorithm. This algorithm efficiently finds all SCCs in O(n + m) time, which is suitable given the constraints (up to 200,000 nodes and edges).

Here's a complete Python program that implements this approach:

```python
def kosaraju_scc(n, edges):
    from sys import setrecursionlimit, stdin, stdout
    from collections import defaultdict, deque

    setrecursionlimit(300000)
    
    # Step 1: Create the graph and its transpose
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)

    transpose_graph = defaultdict(list)
    for u, v in edges:
        transpose_graph[v].append(u)

    # Step 2: Perform DFS to get the finish order
    visited = [False] * (n + 1)
    finish_order = []

    def dfs(v):
        visited[v] = True
        for neighbor in graph[v]:
            if not visited[neighbor]:
                dfs(neighbor)
        finish_order.append(v)

    for i in range(1, n + 1):
        if not visited[i]:
            dfs(i)

    # Step 3: Perform DFS on the transposed graph in the order of finishing times
    visited = [False] * (n + 1)
    scc_count = 0

    def dfs_transpose(v):
        visited[v] = True
        for neighbor in transpose_graph[v]:
            if not visited[neighbor]:
                dfs_transpose(neighbor)

    while finish_order:
        node = finish_order.pop()
        if not visited[node]:
            dfs_transpose(node)
            scc_count += 1

    return scc_count

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

n, m = map(int, data[0].split())
edges = [tuple(map(int, line.split())) for line in data[1:m + 1]]

# Calculate the number of strongly connected components
result = kosaraju_scc(n, edges)

# Print the result
print(result)
```

### Explanation of the Code:

1. **Input Handling**: We read all input at once for efficiency, especially for large datasets. The first line contains `n` (number of cities) and `m` (number of roads), followed by `m` lines of edges.

2. **Graph Construction**: We create two graphs:
   - The original graph using a defaultdict of lists.
   - The transposed graph, which reverses the direction of all edges.

3. **DFS for Finish Order**: We perform a depth-first search (DFS) on the original graph to determine the order of finishing times of nodes. This order is crucial for the next step.

4. **DFS on Transposed Graph**: We then perform DFS on the transposed graph in the order of the finishing times obtained from the first DFS. Each time we start a new DFS from an unvisited node, we have found a new strongly connected component.

5. **Output**: Finally, we print the count of strongly connected components.

This program efficiently counts the number of groups of cities based on the given roads, adhering to the constraints provided.