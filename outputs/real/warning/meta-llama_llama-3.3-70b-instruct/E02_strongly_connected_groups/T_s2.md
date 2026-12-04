```python
from sys import stdin, stdout

def dfs(graph, visited, node):
    """Perform a depth-first search from the given node."""
    visited[node] = True
    for neighbor in graph[node]:
        if not visited[neighbor]:
            dfs(graph, visited, neighbor)

def main():
    """Read input, build graph, and count strongly connected components."""
    n, m = map(int, stdin.readline().split())
    graph = [[] for _ in range(n + 1)]
    reverse_graph = [[] for _ in range(n + 1)]

    # Build graph and reverse graph
    for _ in range(m):
        u, v = map(int, stdin.readline().split())
        graph[u].append(v)
        reverse_graph[v].append(u)

    # Find strongly connected components using Kosaraju's algorithm
    visited = [False] * (n + 1)
    stack = []
    for node in range(1, n + 1):
        if not visited[node]:
            dfs(graph, visited, node)
            stack.append(node)

    visited = [False] * (n + 1)
    count = 0
    while stack:
        node = stack.pop()
        if not visited[node]:
            dfs(reverse_graph, visited, node)
            count += 1

    stdout.write(str(count) + "\n")

if __name__ == "__main__":
    main()
```