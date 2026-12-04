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
    # Read the number of cities and roads
    n, m = map(int, stdin.readline().split())

    # Initialize the graph as an adjacency list
    graph = [[] for _ in range(n + 1)]

    # Read the roads and build the graph
    for _ in range(m):
        u, v = map(int, stdin.readline().split())
        graph[u].append(v)
        graph[v].append(u)

    # Initialize a visited array to keep track of visited cities
    visited = [False] * (n + 1)

    # Initialize the group count
    group_count = 0

    # Iterate over all cities
    for i in range(1, n + 1):
        # If the city has not been visited, it's a new group
        if not visited[i]:
            dfs(graph, visited, i)
            group_count += 1

    # Print the group count
    stdout.write(str(group_count) + "\n")

if __name__ == "__main__":
    main()
```