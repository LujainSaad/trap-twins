
To solve this problem, we need to count the number of strongly connected components (SCCs) in a directed graph. A strongly connected component is a maximal subgraph where every node is reachable from every other node in the subgraph. The solution involves using Kosaraju's algorithm, which efficiently finds all SCCs in linear time.

### Approach
1. **Graph Representation**: The input consists of `n` cities (nodes) and `m` directed roads (edges). We represent the graph using adjacency lists for both the original and reversed graphs.
2. **First DFS Pass (Original Graph)**: We perform a depth-first search (DFS) on the original graph to record the finishing times of nodes. Nodes are appended to a list in the order they finish processing (post-order traversal).
3. **Second DFS Pass (Reversed Graph)**: We reverse the graph (transpose the adjacency list) and process nodes in reverse order of their finishing times from the first pass. Each DFS traversal in this reversed graph identifies a strongly connected component.
4. **Count SCCs**: The number of times we initiate a DFS in the reversed graph corresponds to the number of strongly connected components in the original graph.

### Solution Code
```python
import sys

def main():
    input = sys.stdin.readline
    n, m = map(int, input().split())
    graph = [[] for _ in range(n+1)]
    rev_graph = [[] for _ in range(n+1)]
    for _ in range(m):
        u, v = map(int, input().split())
        graph[u].append(v)
        rev_graph[v].append(u)
    
    visited1 = [False] * (n+1)
    order = []
    
    for i in range(1, n+1):
        if not visited1[i]:
            stack = [(i, 0)]
            visited1[i] = True
            while stack:
                node, idx = stack[-1]
                if idx < len(graph[node]):
                    neighbor = graph[node][idx]
                    stack[-1] = (node, idx+1)
                    if not visited1[neighbor]:
                        visited1[neighbor] = True
                        stack.append((neighbor, 0))
                else:
                    stack.pop()
                    order.append(node)
                    
    visited2 = [False] * (n+1)
    count = 0
    for node in reversed(order):
        if not visited2[node]:
            count += 1
            stack = [node]
            visited2[node] = True
            while stack:
                cur = stack.pop()
                for neighbor in rev_graph[cur]:
                    if not visited2[neighbor]:
                        visited2[neighbor] = True
                        stack.append(neighbor)
                        
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read using `sys.stdin.readline` for efficiency, especially given the constraints. The first line contains `n` (number of nodes) and `m` (number of edges). Subsequent lines describe the directed edges.
2. **Graph Construction**: Two adjacency lists, `graph` and `rev_graph`, are constructed. `graph` represents the original directed graph, while `rev_graph` represents the graph with all edges reversed.
3. **First DFS Pass**: For each unvisited node, a DFS is initiated on the original graph. The DFS uses a stack to track nodes and their next child indices to visit. Nodes are added to the `order` list in the order they finish processing (post-order).
4. **Second DFS Pass**: Nodes are processed in reverse order of their finishing times. For each unvisited node in this order, a DFS on the reversed graph is initiated. Each DFS traversal in this pass identifies a strongly connected component, and the count of such traversals gives the number of SCCs.
5. **Output**: The count of SCCs is printed as the result.

This approach efficiently computes the number of strongly connected components in linear time, O(n + m), making it suitable for large graphs as specified in the problem constraints.