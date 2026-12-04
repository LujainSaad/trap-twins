To solve this problem, we need to determine the number of connected components in an undirected graph. A connected component is a group of nodes where any two nodes are connected via a path, and no node is connected to any node outside the group. The solution involves reading the graph structure and then traversing it to count these components efficiently.

### Approach
1. **Graph Representation**: Represent the graph using an adjacency list. Each node (city) will have a list of its adjacent nodes (connected cities).
2. **Traversal for Connected Components**: Use a BFS (Breadth-First Search) approach to traverse the graph. For each unvisited node, initiate a BFS to visit all reachable nodes, marking them as visited. Each BFS initiation corresponds to a new connected component.
3. **Counting Components**: The number of times BFS is initiated gives the count of connected components in the graph.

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
    
    idx = 2
    for _ in range(m):
        u = int(data[idx])
        v = int(data[idx+1])
        idx += 2
        graph[u].append(v)
        graph[v].append(u)
    
    visited = [False] * (n+1)
    count = 0
    q = deque()
    
    for i in range(1, n+1):
        if not visited[i]:
            count += 1
            visited[i] = True
            q.append(i)
            while q:
                cur = q.popleft()
                for neighbor in graph[cur]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        q.append(neighbor)
    
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints. The first two values are the number of nodes (n) and edges (m).
2. **Graph Construction**: An adjacency list `graph` is built where each index represents a node, and the list at each index contains all nodes connected to it.
3. **BFS Traversal**: For each node from 1 to n, if the node hasn't been visited, a BFS is initiated. The BFS explores all reachable nodes from the starting node, marking them as visited. Each BFS initiation increments the component count.
4. **Output Result**: The total count of connected components is printed after processing all nodes.

This approach efficiently counts the connected components by leveraging BFS to explore each component fully once, ensuring optimal performance even for large graphs. The use of a deque for BFS ensures efficient queue operations during traversal. The solution handles edge cases such as graphs with no edges (outputting n) and isolated nodes correctly.