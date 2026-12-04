To solve this problem, we need to count the number of strongly connected components (SCCs) in a directed graph. A strongly connected component is a subset of vertices where every vertex is reachable from every other vertex in the subset. The solution involves using Kosaraju's algorithm, which efficiently finds all SCCs in linear time.

### Approach
1. **Graph Representation**: Read the input to construct the directed graph and its reverse (transpose) graph. The reverse graph is used in the second pass of Kosaraju's algorithm.
2. **First DFS Pass**: Perform a depth-first search (DFS) on the original graph to determine the order of nodes based on their finishing times (post-order traversal). Nodes are pushed onto a stack as they finish processing.
3. **Second DFS Pass**: Process nodes from the stack (in reverse order of finishing times) and perform DFS on the reverse graph. Each DFS tree discovered in this pass corresponds to a strongly connected component.
4. **Count SCCs**: The number of DFS trees encountered during the second pass gives the count of strongly connected components in the graph.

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
    graph = [[] for _ in range(n)]
    rev_graph = [[] for _ in range(n)]
    
    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        index += 2
        u -= 1
        v -= 1
        graph[u].append(v)
        rev_graph[v].append(u)
    
    visited1 = [False] * n
    stack = []
    stack2 = []
    
    for i in range(n):
        if not visited1[i]:
            stack.append(i)
            while stack:
                node = stack.pop()
                if node >= 0:
                    if visited1[node]:
                        continue
                    visited1[node] = True
                    stack.append(~node)
                    for neighbor in graph[node]:
                        if not visited1[neighbor]:
                            stack.append(neighbor)
                else:
                    original_node = ~node
                    stack2.append(original_node)
                    
    visited2 = [False] * n
    count = 0
    
    while stack2:
        node = stack2.pop()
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

if __name__ == '__main__':
    main()
```

### Explanation
1. **Graph Construction**: The input is read and parsed to construct the original graph and its reverse. Each edge from `u` to `v` is added to the original graph, and the reverse edge from `v` to `u` is added to the reverse graph.
2. **First DFS Pass**: The algorithm iterates over all nodes. For each unvisited node, it initiates a DFS. During the DFS, nodes are marked as visited, and their neighbors are processed. When backtracking, nodes are pushed onto a stack (`stack2`) in the order they finish processing.
3. **Second DFS Pass**: Nodes are processed from `stack2` (which contains nodes in decreasing order of finishing times). For each unvisited node, a DFS is performed on the reverse graph. Each DFS tree discovered in this pass represents a strongly connected component, and the count of such trees is incremented.
4. **Output**: The total count of strongly connected components is printed.

This approach efficiently counts the SCCs using two DFS passes, ensuring optimal performance even for large graphs. The use of iterative DFS avoids recursion depth issues and handles large inputs effectively.