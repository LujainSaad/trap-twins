To solve this problem, we need to count the number of strongly connected components (SCCs) in a directed graph. A strongly connected component is a subset of nodes where every node is reachable from every other node in the subset. The solution involves using Kosaraju's algorithm, which efficiently finds all SCCs in linear time.

### Approach
1. **Graph Representation**: Read the input to construct the directed graph and its reverse (transpose) graph. The reverse graph is used in the second pass of Kosaraju's algorithm.
2. **First DFS Pass**: Perform a depth-first search (DFS) on the original graph to record nodes in the order of their finishing times (post-order traversal). This is done iteratively to avoid recursion depth issues.
3. **Second DFS Pass**: Process nodes from the finishing order in reverse (from last to first) and perform DFS on the reverse graph. Each DFS in this pass identifies all nodes in a strongly connected component.
4. **Count SCCs**: The number of SCCs is counted by incrementing a counter each time a new DFS starts in the second pass, indicating the discovery of a new SCC.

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
    order = []
    
    for i in range(1, n+1):
        if not visited1[i]:
            stack = []
            stack.append((i, 0))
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
    
    for i in range(len(order)-1, -1, -1):
        node = order[i]
        if not visited2[node]:
            count += 1
            stack_dfs = [node]
            visited2[node] = True
            while stack_dfs:
                cur = stack_dfs.pop()
                for neighbor in rev_graph[cur]:
                    if not visited2[neighbor]:
                        visited2[neighbor] = True
                        stack_dfs.append(neighbor)
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Graph Construction**: The input is read and parsed into two adjacency lists: `graph` for the original directed graph and `rev_graph` for its reverse.
2. **First DFS Pass**: The algorithm iterates over each node from 1 to `n`. For each unvisited node, it performs an iterative DFS, pushing nodes onto a stack along with the current index of the neighbor being processed. Once all neighbors are processed, the node is added to the `order` list in post-order.
3. **Second DFS Pass**: Nodes are processed in reverse order from the `order` list. For each unvisited node, a DFS is initiated on the reverse graph. All nodes visited during this DFS belong to the same SCC, and the count is incremented.
4. **Output**: The total count of SCCs is printed.

This approach efficiently handles large graphs by using iterative DFS to avoid recursion limits and processes nodes in linear time relative to the number of nodes and edges. The reverse graph ensures that each SCC is correctly identified in the second pass.