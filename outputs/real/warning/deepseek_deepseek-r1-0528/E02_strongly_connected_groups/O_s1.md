To solve this problem, we need to count the number of connected components in an undirected graph. The graph is represented by cities (nodes) and roads (edges). Two cities belong to the same group if there is a path between them. The solution involves traversing the graph to identify all connected components.

### Approach
1. **Graph Representation**: We represent the graph using an adjacency list. Each city (node) has a list of its neighboring cities (nodes connected by roads).
2. **Handling Duplicates and Self-loops**: While reading the input, we skip self-loops (edges from a city to itself) to avoid unnecessary processing. Duplicate edges are handled naturally by the adjacency list, though they might lead to multiple entries. However, the BFS traversal ensures each node is processed only once.
3. **BFS Traversal**: We use Breadth-First Search (BFS) to explore each connected component. Starting from an unvisited node, we mark all reachable nodes as visited. Each BFS initiation corresponds to a new connected component.
4. **Counting Components**: The number of times we initiate BFS gives the count of connected components in the graph.

### Solution Code
```python
import collections
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
        
    n = int(data[0])
    m = int(data[1])
    
    adj = [[] for _ in range(n+1)]
    
    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        index += 2
        if u == v:
            continue
        adj[u].append(v)
        adj[v].append(u)
    
    visited = [False] * (n+1)
    count = 0
    queue = collections.deque()
    
    for i in range(1, n+1):
        if not visited[i]:
            count += 1
            visited[i] = True
            queue.append(i)
            while queue:
                node = queue.popleft()
                for neighbor in adj[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        queue.append(neighbor)
                        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities (n) and roads (m).
2. **Building Adjacency List**: For each road, we add the connected cities to each other's adjacency lists, skipping self-loops (edges from a city to itself).
3. **BFS for Component Detection**: We initialize a visited array to keep track of visited cities. For each unvisited city, we initiate BFS:
   - Mark the city as visited.
   - Enqueue the city.
   - Process each neighbor: if unvisited, mark it as visited and enqueue it.
4. **Counting Components**: Each BFS initiation corresponds to a new connected component. The count of these initiations is the answer.
5. **Output**: The total count of connected components is printed.

This approach efficiently handles the constraints by leveraging BFS for connected component detection, ensuring optimal performance with a time complexity of O(n + m). The space complexity is O(n + m) due to the storage of the adjacency list and auxiliary data structures.