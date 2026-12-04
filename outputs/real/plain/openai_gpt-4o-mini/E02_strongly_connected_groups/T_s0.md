To solve the problem of counting the number of strongly connected components (SCCs) in a directed graph, we can use Kosaraju's algorithm. This algorithm efficiently finds all SCCs in O(n + m) time, which is suitable given the constraints of the problem.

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

    # Step 2: Perform a DFS to determine the finishing order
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

1. **Input Handling**: The program reads the number of cities (`n`) and roads (`m`), followed by the directed edges between the cities.

2. **Graph Representation**: We use a dictionary to represent the directed graph and its transposed version.

3. **DFS for Finishing Order**: We perform a depth-first search (DFS) on the original graph to determine the finishing order of nodes. This order is crucial for the next step.

4. **Transposing the Graph**: We create a transposed version of the graph where all edges are reversed.

5. **DFS on Transposed Graph**: We perform another DFS on the transposed graph, processing nodes in the order defined by the finishing stack. Each time we start a new DFS from an unvisited node, we have found a new strongly connected component.

6. **Counting SCCs**: We maintain a count of how many times we initiate a DFS on the transposed graph, which gives us the number of strongly connected components.

### Complexity:
- The time complexity is O(n + m), which is efficient for the input limits.
- The space complexity is also O(n + m) due to the storage of the graph and its transposed version.

This program will correctly count the number of groups of cities based on the provided directed roads.