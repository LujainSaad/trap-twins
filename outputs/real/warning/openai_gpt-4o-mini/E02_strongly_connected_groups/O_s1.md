To solve the problem of counting the number of connected components (or groups) in a graph represented by cities and roads, we can use Depth-First Search (DFS) or Breadth-First Search (BFS). Given the constraints, we need an efficient approach to handle up to 200,000 cities and roads.

Here's a step-by-step breakdown of the approach:

1. **Graph Representation**: We'll represent the graph using an adjacency list, which is efficient for sparse graphs.

2. **Traversal Method**: We'll use DFS to explore the graph. Each time we start a DFS from an unvisited city, we identify a new group.

3. **Counting Groups**: We'll maintain a count of how many times we initiate a DFS, which corresponds to the number of connected components.

4. **Input Handling**: We'll read the input, construct the graph, and then perform the DFS to count the groups.

Here's the complete Python program implementing this solution:

```python
def main():
    import sys
    from sys import stdin, stdout
    from collections import defaultdict, deque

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
            dfs(city)
            group_count += 1
    
    # Output the number of groups
    stdout.write(str(group_count) + '\n')

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- **Input Handling**: We read all input at once for efficiency, especially with large inputs. The first line contains `n` (number of cities) and `m` (number of roads). The subsequent lines contain pairs of cities connected by roads.
- **Graph Construction**: We use a `defaultdict` to create an adjacency list, where each city points to a list of its directly connected cities.
- **DFS Function**: The `dfs` function uses an iterative approach with a stack to avoid recursion depth issues. It marks all reachable cities from the starting city as visited.
- **Counting Groups**: We iterate through each city, and if it hasn't been visited, we start a DFS from that city, which indicates a new group. We increment our group count each time we start a new DFS.

This solution efficiently counts the number of connected components in the graph, adhering to the problem's constraints.