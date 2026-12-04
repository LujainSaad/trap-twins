To solve the problem of counting the number of strongly connected components (SCCs) in a directed graph, we can use Kosaraju's algorithm. This algorithm efficiently finds all SCCs in linear time relative to the number of vertices and edges, making it suitable for the input limits provided.

Here's a complete Python program that implements this approach:

```python
def kosaraju_scc(n, edges):
    from sys import setrecursionlimit, stdin, stdout
    from collections import defaultdict, deque

    setrecursionlimit(10**6)
    
    # Step 1: Create the graph and its transpose
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
    
    # Transpose the graph
    transposed_graph = defaultdict(list)
    for u, v in edges:
        transposed_graph[v].append(u)
    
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

    # Step 3: Perform DFS on the transposed graph in the order of finishing times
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

1. **Graph Representation**: We use a dictionary of lists to represent the directed graph and its transposed version.

2. **DFS for Finishing Order**: We perform a depth-first search (DFS) on the original graph to determine the finishing order of nodes. This order is crucial for the next step.

3. **Transpose and Second DFS**: After obtaining the finishing order, we perform another DFS on the transposed graph. Each time we start a new DFS from an unvisited node, we have found a new strongly connected component.

4. **Counting SCCs**: We maintain a count of how many times we initiate a DFS on the transposed graph, which gives us the number of strongly connected components.

5. **Input Handling**: The program reads input directly from standard input, which is suitable for competitive programming environments.

This implementation is efficient and works within the constraints provided, handling up to 200,000 cities and roads effectively.