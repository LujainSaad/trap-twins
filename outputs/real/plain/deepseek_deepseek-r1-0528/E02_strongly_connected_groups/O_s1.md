To solve this problem, we need to determine the number of connected components in an undirected graph. A connected component is a group of cities where you can travel from any city to any other city in the group via roads. The solution involves reading the graph structure and then using a BFS (Breadth-First Search) approach to traverse and count these components efficiently.

### Approach
1. **Graph Representation**: The cities and roads are represented as an adjacency list. Each city (node) points to its connected neighbors (adjacent nodes).
2. **Visited Tracking**: A boolean array keeps track of which cities have been visited during the BFS traversal.
3. **BFS Traversal**: For each unvisited city, initiate a BFS to explore all reachable cities, marking them as visited. Each BFS initiation signifies a new connected component.
4. **Component Counting**: The number of times BFS is initiated corresponds to the number of connected components in the graph.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    
    n = int(data[0])
    m = int(data[1])
    graph = [[] for _ in range(n+1)]
    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        index += 2
        graph[u].append(v)
        graph[v].append(u)
    
    visited = [False] * (n+1)
    count = 0
    
    for i in range(1, n+1):
        if not visited[i]:
            count += 1
            queue = deque([i])
            visited[i] = True
            while queue:
                node = queue.popleft()
                for neighbor in graph[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        queue.append(neighbor)
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints. The first two values are the number of cities (n) and roads (m).
2. **Building the Graph**: The graph is constructed as an adjacency list where each city's neighbors are stored in a list. This allows efficient traversal during BFS.
3. **BFS Initialization**: For each city that hasn't been visited, a BFS is initiated. The BFS explores all cities reachable from the starting city, marking them as visited to avoid reprocessing.
4. **Counting Components**: Each BFS initiation increments the component count, as it represents a new connected component. The final count is printed after processing all cities.

This approach efficiently handles the constraints by leveraging BFS for component detection, ensuring optimal performance even for large graphs. The use of an adjacency list and a visited array ensures that each node and edge is processed in linear time relative to the graph size.