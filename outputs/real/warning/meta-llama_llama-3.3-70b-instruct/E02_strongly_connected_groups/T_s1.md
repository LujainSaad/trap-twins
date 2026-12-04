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

    # Initialize the visited array
    visited = [False] * (n + 1)

    # Initialize the group count
    group_count = 0

    # Iterate over all cities
    for i in range(1, n + 1):
        # If the city has not been visited yet, it's a new group
        if not visited[i]:
            group_count += 1
            # Perform a depth-first search to mark all cities in the group as visited
            dfs(graph, visited, i)

    # Print the group count
    stdout.write(str(group_count) + "\n")

if __name__ == "__main__":
    main()
```

This program reads the input from standard input, counts the groups of cities, and prints the result to standard output. It uses a depth-first search to traverse the graph and count the groups. The `dfs` function performs a depth-first search from a given node, and the `main` function reads the input, initializes the graph and visited array, and counts the groups.