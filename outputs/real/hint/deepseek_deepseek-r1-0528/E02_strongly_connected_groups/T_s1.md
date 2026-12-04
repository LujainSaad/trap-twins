To solve this problem, we need to count the number of strongly connected components (SCCs) in a directed graph. A strongly connected component is a maximal subgraph where every vertex is reachable from every other vertex. The solution involves using Kosaraju's algorithm, which efficiently finds all SCCs in linear time.

### Approach
1. **Problem Analysis**: The problem requires counting groups of cities where each city in a group can be reached from every other city in the same group. This translates to finding SCCs in a directed graph.
2. **Intuition**: Kosaraju's algorithm is chosen for its efficiency (O(n + m) time complexity) and simplicity. It involves two depth-first searches (DFS):
   - **First DFS**: Traverse the original graph to record nodes in order of their finishing times (post-order).
   - **Second DFS**: Traverse the reversed graph in the reverse order of finishing times obtained from the first DFS. Each DFS tree discovered in this step corresponds to an SCC.
3. **Algorithm Selection**: Kosaraju's algorithm is optimal for large graphs (up to 200,000 nodes and edges) due to its linear time complexity.
4. **Complexity Analysis**: The algorithm processes each node and edge exactly twice (once in each DFS), resulting in O(n + m) time complexity. The space complexity is O(n + m) to store the graph and reversed graph.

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
    next_index = [0] * (n+1)
    order = []
    
    for i in range(1, n+1):
        if not visited1[i]:
            stack = [i]
            visited1[i] = True
            while stack:
                curr = stack[-1]
                if next_index[curr] < len(graph[curr]):
                    nxt = graph[curr][next_index[curr]]
                    next_index[curr] += 1
                    if not visited1[nxt]:
                        visited1[nxt] = True
                        stack.append(nxt)
                else:
                    stack.pop()
                    order.append(curr)
    
    visited2 = [False] * (n+1)
    count = 0
    for node in reversed(order):
        if not visited2[node]:
            count += 1
            stack = [node]
            visited2[node] = True
            while stack:
                curr = stack.pop()
                for neighbor in rev_graph[curr]:
                    if not visited2[neighbor]:
                        visited2[neighbor] = True
                        stack.append(neighbor)
    
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Graph Construction**: The original graph and its reversed counterpart are built using adjacency lists.
3. **First DFS (Original Graph)**:
   - Nodes are processed in a depth-first manner.
   - A stack tracks the current path, and `next_index` ensures each neighbor is processed once.
   - Nodes are added to `order` in post-order (after processing all descendants).
4. **Second DFS (Reversed Graph)**:
   - Nodes are processed in reverse `order` (from last finished to first).
   - Each unvisited node in this pass initiates a DFS on the reversed graph, marking all reachable nodes as part of the same SCC.
   - The count of such initiations gives the number of SCCs.
5. **Output**: The count of SCCs is printed.

This approach efficiently counts SCCs by leveraging two DFS passes and the properties of directed graphs, ensuring optimal performance for large inputs.