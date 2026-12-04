To solve this problem, we need to count the number of strongly connected components (SCCs) in a directed graph. An SCC is a maximal subgraph where every vertex is reachable from every other vertex in the subgraph. The solution involves using Kosaraju's algorithm, which efficiently finds all SCCs in linear time.

### Approach
1. **Problem Analysis**: The problem requires counting the number of groups (SCCs) in a directed graph. Each group consists of cities where you can travel from any city to any other city within the group.
2. **Intuition**: Kosaraju's algorithm is suitable because it efficiently finds all SCCs in O(n + m) time, which is optimal for large graphs (n and m up to 200,000).
3. **Algorithm Selection**: 
   - **Step 1**: Perform a depth-first search (DFS) on the original graph to record the finishing times of nodes. Nodes are pushed onto a stack when their DFS finishes.
   - **Step 2**: Reverse all edges of the graph to create the transpose graph.
   - **Step 3**: Perform DFS on the transpose graph in the order of decreasing finishing times (from the stack). Each DFS tree discovered in this step corresponds to an SCC.
4. **Complexity Analysis**: The algorithm runs in O(n + m) time and space, which is efficient for the given constraints.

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
    
    visited1 = [False] * (n+1)
    order_stack = []
    stack = []
    
    for i in range(1, n+1):
        if visited1[i]:
            continue
        stack.append(i)
        while stack:
            node = stack.pop()
            if node < 0:
                order_stack.append(-node)
            elif visited1[node]:
                continue
            else:
                visited1[node] = True
                stack.append(-node)
                for neighbor in graph[node]:
                    if not visited1[neighbor]:
                        stack.append(neighbor)
    
    visited2 = [False] * (n+1)
    scc_count = 0
    stack2 = []
    
    for i in range(len(order_stack)-1, -1, -1):
        node = order_stack[i]
        if not visited2[node]:
            scc_count += 1
            stack2.append(node)
            visited2[node] = True
            while stack2:
                cur = stack2.pop()
                for neighbor in rev_graph[cur]:
                    if not visited2[neighbor]:
                        visited2[neighbor] = True
                        stack2.append(neighbor)
    
    print(scc_count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first line contains the number of cities (n) and roads (m). Subsequent lines describe the directed roads.
2. **Graph Construction**: Two adjacency lists are built: one for the original graph and another for the transpose graph (edges reversed).
3. **First DFS (Original Graph)**:
   - Iterate through each unvisited node to start DFS.
   - Use a stack to simulate DFS. Nodes are marked as visited when processed. A negative marker is pushed before processing neighbors to record finishing order.
   - The finishing order of nodes is recorded in `order_stack`.
4. **Second DFS (Transpose Graph)**:
   - Process nodes from `order_stack` in reverse order (decreasing finishing time).
   - For each unvisited node, initiate DFS on the transpose graph. Each DFS tree found represents an SCC, incrementing `scc_count`.
5. **Output**: The total count of SCCs is printed.

This approach efficiently counts SCCs using iterative DFS to avoid recursion depth issues, making it suitable for large graphs. The algorithm ensures optimal performance with O(n + m) time and space complexity.