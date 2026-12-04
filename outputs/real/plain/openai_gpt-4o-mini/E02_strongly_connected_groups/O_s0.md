To solve the problem of counting the number of connected groups of cities based on the roads provided, we can represent the cities and roads as a graph. Each city is a node, and each road is an undirected edge between two nodes. The task is to find the number of connected components in this graph.

We can use Depth-First Search (DFS) or Breadth-First Search (BFS) to explore the graph and count the connected components. Below is a complete Python program that implements this solution using DFS.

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
    
    # Read the edges
    for i in range(1, m + 1):
        u, v = map(int, data[i].split())
        graph[u].append(v)
        graph[v].append(u)
    
    visited = [False] * (n + 1)  # To keep track of visited cities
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

1. **Input Reading**: We read all input at once for efficiency, especially given the constraints. The first line contains `n` (number of cities) and `m` (number of roads). The subsequent lines contain pairs of cities that are connected by roads.

2. **Graph Representation**: We use a dictionary of lists (`defaultdict(list)`) to represent the adjacency list of the graph.

3. **Visited List**: We maintain a list `visited` to keep track of which cities have been visited during the DFS traversal.

4. **DFS Function**: The `dfs` function explores all reachable cities from a given starting city. It uses an iterative approach with a stack to avoid recursion depth issues.

5. **Counting Groups**: We iterate through each city. If a city has not been visited, it indicates the start of a new group. We increment the `group_count` and perform a DFS from that city to mark all reachable cities as visited.

6. **Output**: Finally, we print the number of connected groups.

This program efficiently counts the number of connected components in the graph, adhering to the constraints provided.