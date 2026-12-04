To solve this problem, we need to determine the number of connected components in an undirected graph. A connected component is a group of cities where you can travel from any city in the group to any other city in the same group via roads. The solution involves reading the graph structure, traversing each node to explore its connected components, and counting these components.

### Approach
1. **Graph Representation**: Represent the graph using an adjacency list where each node (city) points to a set of its neighbors (connected cities). Using sets ensures that duplicate edges are automatically handled, preventing redundant processing during traversal.
2. **Traversal for Connected Components**: For each unvisited node, initiate a depth-first search (DFS) to explore all reachable nodes. During DFS, mark each visited node to avoid reprocessing. Each initiation of DFS corresponds to a new connected component.
3. **Count Components**: The number of times DFS is initiated gives the count of connected components in the graph.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
        
    n = int(data[0])
    m = int(data[1])
    
    graph = [set() for _ in range(n+1)]
    
    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        index += 2
        graph[u].add(v)
        graph[v].add(u)
    
    visited = [False] * (n+1)
    count = 0
    
    for i in range(1, n+1):
        if not visited[i]:
            count += 1
            stack = [i]
            visited[i] = True
            while stack:
                node = stack.pop()
                for neighbor in graph[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities (n) and roads (m).
2. **Graph Construction**: The graph is built using a list of sets. Each set stores the neighbors of a city, ensuring no duplicate edges.
3. **DFS Traversal**: For each unvisited city, DFS is initiated using a stack. The stack processes each node, marking it as visited and pushing its unvisited neighbors onto the stack. This explores all nodes in the connected component.
4. **Component Counting**: Each time DFS is initiated (indicating a new unvisited component), the component count is incremented. The final count is printed after processing all nodes.

This approach efficiently handles the constraints by leveraging sets to avoid redundant edges and iterative DFS to manage large graphs without recursion depth issues. The complexity is O(n + m) due to each node and edge being processed once.