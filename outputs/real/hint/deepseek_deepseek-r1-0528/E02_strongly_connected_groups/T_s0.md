
To solve this problem, we need to count the number of strongly connected components (SCCs) in a directed graph. A strongly connected component is a subset of vertices where every vertex is reachable from every other vertex in the subset. The solution involves using Kosaraju's algorithm, which efficiently finds all SCCs in linear time.

### Approach
1. **Problem Analysis**: The problem requires counting the number of groups (SCCs) in a directed graph. Each group is defined as a set of cities where you can travel from any city to any other city within the group. The graph can be large (up to 200,000 nodes and edges), so an efficient algorithm is necessary.
2. **Kosaraju's Algorithm**: This algorithm involves two depth-first searches (DFS):
   - **First DFS (Original Graph)**: Traverse the original graph to record the finishing times of nodes (the order in which nodes finish processing).
   - **Second DFS (Reversed Graph)**: Traverse the reversed graph in the reverse order of finishing times from the first DFS. Each DFS tree discovered in this step corresponds to an SCC.
3. **Complexity Analysis**: The algorithm runs in O(n + m) time, where n is the number of nodes and m is the number of edges. This is efficient for the given constraints.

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
    graph = [[] for _ in range(n+1)]
    rev_graph = [[] for _ in range(n+1)]
    
    idx = 2
    for _ in range(m):
        u = int(data[idx])
        v = int(data[idx+1])
        idx += 2
        graph[u].append(v)
        rev_graph[v].append(u)
    
    visited1 = [False] * (n+1)
    next_ptr = [0] * (n+1)
    order = []
    stack = []
    
    for i in range(1, n+1):
        if not visited1[i]:
            visited1[i] = True
            stack.append(i)
            while stack:
                node = stack[-1]
                if next_ptr[node] < len(graph[node]):
                    neighbor = graph[node][next_ptr[node]]
                    next_ptr[node] += 1
                    if not visited1[neighbor]:
                        visited1[neighbor] = True
                        stack.append(neighbor)
                else:
                    stack.pop()
                    order.append(node)
    
    visited2 = [False] * (n+1)
    count = 0
    for i in range(len(order)-1, -1, -1):
        node = order[i]
        if not visited2[node]:
            count += 1
            stack_rev = [node]
            visited2[node] = True
            while stack_rev:
                cur = stack_rev.pop()
                for neighbor in rev_graph[cur]:
                    if not visited2[neighbor]:
                        visited2[neighbor] = True
                        stack_rev.append(neighbor)
    
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of nodes (n) and edges (m). Subsequent lines represent directed edges.
2. **Graph Construction**: Two adjacency lists are built: one for the original graph and another for the reversed graph.
3. **First DFS (Original Graph)**:
   - **Initialization**: A stack is used for iterative DFS. Nodes are processed in order from 1 to n.
   - **Processing**: For each unvisited node, DFS is performed. The `next_ptr` array tracks the next neighbor to visit for each node. Nodes are added to the `order` list when they finish processing (post-order).
4. **Second DFS (Reversed Graph)**:
   - **Processing Order**: Nodes are processed in reverse order of their finishing times from the first DFS.
   - **Counting SCCs**: For each unvisited node in this order, DFS is performed on the reversed graph. Each DFS tree discovered represents an SCC, and the count is incremented.
5. **Output**: The total count of SCCs is printed.

This approach efficiently counts the number of strongly connected components in a directed graph using Kosaraju's algorithm, ensuring optimal performance for large inputs.