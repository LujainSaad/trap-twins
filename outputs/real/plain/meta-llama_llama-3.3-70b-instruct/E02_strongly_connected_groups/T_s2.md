```python
from sys import stdin, stdout

def dfs(graph, visited, node):
    """Perform a depth-first search from the given node."""
    visited[node] = True
    for neighbor in graph[node]:
        if not visited[neighbor]:
            dfs(graph, visited, neighbor)

def main():
    """Read input, build graph, and count groups."""
    n, m = map(int, stdin.readline().split())
    graph = [[] for _ in range(n)]
    reverse_graph = [[] for _ in range(n)]

    # Build the graph and its reverse
    for _ in range(m):
        u, v = map(int, stdin.readline().split())
        u -= 1
        v -= 1
        graph[u].append(v)
        reverse_graph[v].append(u)

    # Find strongly connected components
    visited = [False] * n
    groups = 0
    for i in range(n):
        if not visited[i]:
            dfs(graph, visited, i)
            groups += 1

    # Check if the groups are strongly connected
    visited = [False] * n
    for i in range(n):
        if not visited[i]:
            dfs(reverse_graph, visited, i)

    # Print the number of groups
    stdout.write(str(groups) + "\n")

if __name__ == "__main__":
    main()
```