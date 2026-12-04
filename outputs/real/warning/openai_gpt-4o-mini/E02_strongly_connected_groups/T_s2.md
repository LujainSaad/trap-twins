To solve the problem of counting the number of strongly connected components (SCCs) in a directed graph, we can use Kosaraju's algorithm. This algorithm efficiently finds all SCCs in O(n + m) time, which is suitable given the constraints of the problem.

Here's a step-by-step breakdown of the approach:

1. **Graph Representation**: We'll represent the graph using an adjacency list. Since the roads are directed, we'll maintain a list of outgoing edges for each city.

2. **First DFS Pass**: We perform a depth-first search (DFS) on the original graph to determine the finishing order of the nodes. This helps us understand the order in which we should process the nodes in the next step.

3. **Transpose the Graph**: We create a transposed version of the graph where all the edges are reversed. This is crucial for finding SCCs.

4. **Second DFS Pass**: We perform DFS on the transposed graph in the order of the finishing times obtained from the first DFS. Each time we start a new DFS from an unvisited node, we have found a new SCC.

5. **Count the SCCs**: Each initiation of a DFS from an unvisited node in the transposed graph corresponds to a new group.

Here's the complete implementation in Python:

```python
def main():
    import sys
    from sys import stdin, stdout
    from collections import defaultdict, deque

    input = stdin.read
    data = input().splitlines()
    
    n, m = map(int, data[0].split())
    
    # Step 1: Build the graph and its transpose
    graph = defaultdict(list)
    for i in range(1, m + 1):
        u, v = map(int, data[i].split())
        graph[u].append(v)
    
    # Step 2: First DFS to get the finishing order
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

    # Step 4: Second DFS on the transposed graph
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
- We read the input and construct the directed graph using a `defaultdict` for adjacency lists.
- We perform a DFS to fill a stack with nodes in the order of their finishing times.
- We then create a transposed graph and perform another DFS based on the finishing order to count the SCCs.
- Finally, we output the count of SCCs.

This implementation is efficient and handles the upper limits of the problem constraints effectively.