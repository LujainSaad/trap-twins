To solve the problem of counting the number of connected groups of cities based on the given roads, we can model the cities and roads as an undirected graph. Each city is a node, and each road is an edge connecting two nodes. The task is to find the number of connected components in this graph.

We can use Depth-First Search (DFS) or Breadth-First Search (BFS) to explore the graph and count the connected components. Here's a complete Python program that implements this approach:

```python
def count_groups(n, m, roads):
    from collections import defaultdict, deque

    # Create an adjacency list for the graph
    graph = defaultdict(list)
    for u, v in roads:
        graph[u].append(v)
        graph[v].append(u)

    visited = [False] * (n + 1)  # Track visited cities
    group_count = 0

    def bfs(start):
        queue = deque([start])
        visited[start] = True
        while queue:
            city = queue.popleft()
            for neighbor in graph[city]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)

    # Iterate through all cities
    for city in range(1, n + 1):
        if not visited[city]:  # Found a new group
            bfs(city)
            group_count += 1

    return group_count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    # Read the roads
    roads = [tuple(map(int, line.split())) for line in data[1:m + 1]]
    
    # Get the number of groups
    result = count_groups(n, m, roads)
    
    # Print the result
    print(result)
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (number of cities) and `m` (number of roads). The subsequent lines contain pairs of integers representing the roads.

2. **Graph Representation**: We use a dictionary of lists (adjacency list) to represent the graph. Each city points to a list of cities it is directly connected to.

3. **Visited Tracking**: An array `visited` is used to keep track of which cities have been visited during the BFS traversal.

4. **BFS Function**: The `bfs` function explores all cities connected to a starting city. It marks cities as visited and adds unvisited neighbors to the queue.

5. **Counting Groups**: We iterate through each city. If a city has not been visited, it indicates the start of a new group. We perform a BFS from that city and increment the group count.

6. **Output**: Finally, the number of groups is printed.

### Complexity:
- Time Complexity: O(n + m), where n is the number of cities and m is the number of roads. This is efficient for the input limits.
- Space Complexity: O(n + m) for storing the graph and the visited list. 

This solution efficiently counts the number of connected components in the graph representing the cities and roads.