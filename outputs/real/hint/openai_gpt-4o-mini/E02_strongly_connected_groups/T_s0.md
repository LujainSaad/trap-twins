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
    
    # Step 3: Transpose the graph
    transposed_graph = defaultdict(list)
    for u, v in edges:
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

2. **Graph Construction**: We build the original graph and its transposed version. The transposed graph is created by reversing the direction of all edges.

3. **DFS for Finish Order**: We perform a depth-first search (DFS) on the original graph to determine the finishing order of nodes. This order is stored in a stack.

4. **DFS on Transposed Graph**: We then perform DFS on the transposed graph using the finishing order from the stack. Each time we start a DFS from an unvisited node, we have found a new strongly connected component.

5. **Counting SCCs**: The number of times we initiate a DFS on the transposed graph corresponds to the number of strongly connected components.

6. **Output**: Finally, the program prints the count of SCCs.

This implementation efficiently handles the problem within the constraints provided.