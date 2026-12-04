```python
from sys import stdin, stdout

def dfs(graph, visited, node):
    """Perform a depth-first search from the given node."""
    visited[node] = True
    for neighbor in graph[node]:
        if not visited[neighbor]:
            dfs(graph, visited, neighbor)

def main():
    """Read input, count groups, and print the result."""
    n, m = map(int, stdin.readline().split())
    graph = [[] for _ in range(n)]
    reverse_graph = [[] for _ in range(n)]

    # Read edges and build the graph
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

    # Check if each group is strongly connected
    visited = [False] * n
    for i in range(n):
        if not visited[i]:
            stack = [i]
            visited[i] = True
            while stack:
                node = stack.pop()
                for neighbor in reverse_graph[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)
            # If the group is not strongly connected, increment the group count
            if not all(visited[j] for j in range(n) if any(j in path for path in [graph[k] for k in range(n) if visited[k]])):
                groups -= 1
                break

    # Print the number of groups
    stdout.write(str(groups) + '\n')

if __name__ == "__main__":
    main()
```