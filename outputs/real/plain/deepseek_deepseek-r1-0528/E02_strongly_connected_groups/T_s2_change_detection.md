Yes, this problem matches the well-known **Strongly Connected Components (SCC)** problem in directed graphs. The task is to count the number of SCCs, where an SCC is defined as a maximal subgraph where every pair of vertices is mutually reachable.

### Key Differences from the Classic SCC Problem:
1. **Output Requirement**:  
   - **Classic Problem**: Typically requires identifying/labeling each SCC.  
   - **This Version**: Only requires counting the number of SCCs (no need to store or list components).

2. **Algorithm Optimization**:  
   - **Classic Problem**: Often stores component labels or sizes.  
   - **This Version**: Can optimize by counting SCCs directly during traversal without storing component details.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    m = int(data[1])
    graph = [[] for _ in range(n+1)]
    rev_graph = [[] for _ in range(n+1)]
    
    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        index += 2
        graph[u].append(v)
        rev_graph[v].append(u)
    
    visited = [False] * (n+1)
    order = []
    
    for i in range(1, n+1):
        if not visited[i]:
            stack = [(i, 0)]
            visited[i] = True
            while stack:
                node, idx = stack[-1]
                if idx < len(graph[node]):
                    neighbor = graph[node][idx]
                    stack[-1] = (node, idx+1)
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append((neighbor, 0))
                else:
                    stack.pop()
                    order.append(node)
    
    visited = [False] * (n+1)
    count = 0
    
    for node in reversed(order):
        if not visited[node]:
            count += 1
            stack = [node]
            visited[node] = True
            while stack:
                cur = stack.pop()
                for neighbor in rev_graph[cur]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Graph Construction**:  
   - Reads input to build the original directed graph and its reverse (for the second DFS pass).

2. **First DFS Pass**:  
   - Uses iterative DFS to traverse nodes in the original graph.  
   - Records nodes in `order` by their finishing times (post-order).

3. **Second DFS Pass**:  
   - Processes nodes from `order` in reverse (highest finishing time first).  
   - For each unvisited node, initiates DFS on the reversed graph to mark all nodes in the same SCC.  
   - Increments `count` for each new SCC root encountered.

4. **Output**:  
   - Prints the total count of SCCs, which is the solution.

This approach efficiently counts SCCs using Kosaraju's algorithm with iterative DFS to handle large graphs within constraints.