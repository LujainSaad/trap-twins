To solve the problem of counting the number of connected groups (or components) in a graph represented by cities and roads, we can use Depth-First Search (DFS) or Breadth-First Search (BFS). Given the constraints, we will implement the solution using DFS.

Here's a step-by-step breakdown of the approach:

1. **Graph Representation**: We'll represent the cities and roads using an adjacency list. Each city will have a list of directly connected cities.

2. **Visited Tracking**: We'll maintain a list to track which cities have been visited to avoid counting the same group multiple times.

3. **DFS Implementation**: For each unvisited city, we will initiate a DFS to explore all reachable cities from that city, marking them as visited. Each initiation of DFS corresponds to discovering a new group.

4. **Counting Groups**: We'll maintain a counter that increments each time we start a DFS from an unvisited city.

Here’s the complete Python program implementing the above logic:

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
    
    # Count the number of groups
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
- We read all input at once for efficiency, especially given the potential size of the input.
- We construct the graph using a `defaultdict` to handle the adjacency list.
- We define a `dfs` function that uses an iterative approach with a stack to explore all connected cities.
- We loop through all cities, and for each unvisited city, we initiate a DFS and increment our group count.
- Finally, we print the total number of groups.

### Complexity:
- **Time Complexity**: O(n + m), where n is the number of cities and m is the number of roads. Each city and road is processed once.
- **Space Complexity**: O(n + m) for the graph representation and O(n) for the visited list.

This solution efficiently counts the number of connected components in the graph, adhering to the problem's constraints.