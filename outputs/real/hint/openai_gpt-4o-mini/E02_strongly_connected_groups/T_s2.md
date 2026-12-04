To solve the problem of counting the number of strongly connected components (SCCs) in a directed graph, we can use Kosaraju's algorithm. This algorithm efficiently identifies all SCCs in O(n + m) time, which is suitable given the constraints of the problem.

Here's a complete Python program that implements this solution:

```python
def kosaraju_scc(n, edges):
    from sys import setrecursionlimit, stdin, stdout
    from collections import defaultdict, deque

    setrecursionlimit(10**6)
    
    # Step 1: Create the graph and its transpose
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)

    transpose_graph = defaultdict(list)
    for u, v in edges:
        transpose_graph[v].append(u)

    # Step 2: Perform DFS to get the finish order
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

    # Step 3: Perform DFS on the transposed graph in the order of finishing times
    visited = [False] * (n + 1)
    scc_count = 0

    def dfs_transpose(v):
        visited[v] = True
        for neighbor in transpose_graph[v]:
            if not visited[neighbor]:
                dfs_transpose(neighbor)

    while finish_stack:
        node = finish_stack.pop()
        if not visited[node]:
            dfs_transpose(node)
            scc_count += 1

    return scc_count

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, m = map(int, data[0].split())
    edges = [tuple(map(int, line.split())) for line in data[1:m + 1]]
    
    result = kosaraju_scc(n, edges)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Graph Representation**: We use a dictionary of lists to represent the graph and its transpose. Each city is a node, and each road is a directed edge.

2. **First DFS (to determine finishing order)**: We perform a depth-first search (DFS) on the original graph to determine the order in which nodes finish. This order is stored in `finish_stack`.

3. **Transpose the Graph**: We create a transposed version of the graph where all edges are reversed.

4. **Second DFS (on transposed graph)**: We perform DFS on the transposed graph in the order defined by `finish_stack`. Each time we start a new DFS from an unvisited node, we have found a new strongly connected component, so we increment our `scc_count`.

5. **Input Handling**: The program reads input directly from standard input, which is suitable for competitive programming environments.

6. **Output**: Finally, we print the number of strongly connected components.

This program efficiently counts the number of groups of cities that are mutually reachable, as required by the problem statement.