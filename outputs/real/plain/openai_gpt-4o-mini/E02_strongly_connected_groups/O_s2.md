To solve the problem of counting the number of connected groups of cities based on the roads connecting them, we can represent the cities and roads as a graph. We will use Depth-First Search (DFS) to explore the graph and count the connected components.

Here's a complete Python program that implements this solution:

```python
def main():
    import sys
    from sys import stdin, stdout
    from collections import defaultdict

    input = stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    # Create an adjacency list for the graph
    graph = defaultdict(list)
    
    # Read the roads and build the graph
    for i in range(1, m + 1):
        u, v = map(int, data[i].split())
        graph[u].append(v)
        graph[v].append(u)
    
    visited = [False] * (n + 1)  # To track visited cities
    group_count = 0
    
    def dfs(city):
        stack = [city]
        while stack:
            current = stack.pop()
            for neighbor in graph[current]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)

    # Count connected components
    for city in range(1, n + 1):
        if not visited[city]:
            visited[city] = True
            group_count += 1
            dfs(city)
    
    # Output the number of groups
    stdout.write(str(group_count) + '\n')

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: We read all input at once for efficiency, especially since the constraints allow for a large number of cities and roads.

2. **Graph Representation**: We use a dictionary of lists (an adjacency list) to represent the graph. Each city points to a list of cities it is directly connected to via roads.

3. **Visited List**: We maintain a list to track which cities have been visited during the DFS traversal.

4. **DFS Function**: The `dfs` function explores all cities connected to a given starting city. It uses an iterative approach with a stack to avoid recursion depth issues.

5. **Counting Groups**: We iterate through each city. If a city hasn't been visited, it indicates the start of a new group. We then perform a DFS from that city to mark all reachable cities as visited.

6. **Output**: Finally, we print the total number of groups found.

This program efficiently counts the number of connected components in the graph, adhering to the problem's constraints.