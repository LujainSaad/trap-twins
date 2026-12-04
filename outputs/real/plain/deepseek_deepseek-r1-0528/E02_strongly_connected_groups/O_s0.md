To solve this problem, we need to count the number of connected components in an undirected graph. The graph is represented by `n` cities (nodes) and `m` roads (edges). Two cities belong to the same group if there is a path between them. The solution involves traversing the graph to identify all connected components.

### Approach
1. **Graph Representation**: We represent the graph using an adjacency list. Each city (node) has a list of its neighboring cities (nodes connected by roads).
2. **Visited Tracking**: We maintain a visited array to keep track of which cities have been processed. Initially, all cities are marked as unvisited.
3. **Depth-First Search (DFS)**: For each unvisited city, we initiate a DFS to explore all reachable cities. Each DFS call processes a connected component. The number of such DFS calls gives the number of connected components.
4. **Iterative DFS**: To avoid recursion depth issues and for efficiency, we use an iterative DFS approach with a stack. This ensures that even for large graphs, the solution remains efficient and within memory limits.

### Solution Code
```python
def main():
    import sys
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
            stack = [i]
            visited[i] = True
            while stack:
                node = stack.pop()
                for neighbor in graph[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)
    
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of cities) and `m` (number of roads).
2. **Graph Construction**: An adjacency list `graph` is built where each index represents a city, and the list at each index contains all cities directly connected to it.
3. **Visited Array**: The `visited` array tracks which cities have been processed to avoid reprocessing and to ensure each city is only part of one component.
4. **Component Counting**: For each unvisited city, a DFS is initiated using a stack. The stack processes each city, marks it as visited, and adds its unvisited neighbors to the stack. Each DFS initiation corresponds to a new connected component.
5. **Output**: The total count of connected components is printed, which is the solution to the problem.

This approach efficiently handles the constraints by leveraging an iterative DFS to explore each connected component, ensuring optimal performance even for large graphs.