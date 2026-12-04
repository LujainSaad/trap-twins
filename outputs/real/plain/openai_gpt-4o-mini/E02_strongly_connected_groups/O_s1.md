To solve the problem of counting the number of connected groups of cities based on the roads connecting them, we can model the cities and roads as an undirected graph. The cities are represented as nodes, and the roads as edges. The task is to find the number of connected components in this graph.

We can use Depth First Search (DFS) or Breadth First Search (BFS) to explore the graph and count the connected components. Below is a complete Python program that implements this approach using DFS.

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
            dfs(city)
            group_count += 1
    
    # Output the number of groups
    stdout.write(f"{group_count}\n")

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
1. **Input Handling**: The program reads all input at once for efficiency, especially given the constraints. It splits the input into lines and processes the first line to get the number of cities (`n`) and roads (`m`).

2. **Graph Representation**: We use a `defaultdict` from the `collections` module to create an adjacency list for the graph. Each city points to a list of cities it is directly connected to via roads.

3. **DFS Function**: The `dfs` function explores all cities connected to a given starting city. It uses a stack to implement the DFS iteratively, marking cities as visited.

4. **Counting Groups**: We iterate through each city. If a city hasn't been visited, it indicates the start of a new group. We call the `dfs` function to mark all cities in that group as visited and increment the group count.

5. **Output**: Finally, we print the number of connected groups.

### Complexity:
- **Time Complexity**: O(n + m), where `n` is the number of cities and `m` is the number of roads. This is efficient given the constraints.
- **Space Complexity**: O(n + m) for storing the graph and the visited list.

This solution efficiently counts the number of connected components in the graph representing the cities and roads.