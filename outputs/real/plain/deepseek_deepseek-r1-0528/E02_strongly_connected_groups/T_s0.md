To solve this problem, we need to count the number of strongly connected components (SCCs) in a directed graph. A strongly connected component is a maximal subgraph where every node is reachable from every other node. The solution involves using Kosaraju's algorithm, which efficiently finds all SCCs in linear time.

### Approach
1. **Graph Representation**: Read the input to construct the original directed graph and its reverse. The reverse graph is used in the second pass of Kosaraju's algorithm.
2. **First DFS Pass (Order Determination)**: Perform a depth-first search (DFS) on the original graph to determine the order of nodes based on their finishing times. Nodes are added to a stack in the order they finish processing (post-order).
3. **Second DFS Pass (SCC Counting)**: Perform a DFS on the reverse graph, processing nodes in the reverse order of their finishing times from the first pass. Each DFS traversal in this pass identifies a strongly connected component. The number of such traversals gives the count of SCCs.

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
    stack = []
    order = []
    
    for i in range(1, n+1):
        if visited1[i]:
            continue
        stack.append(i)
        visited1[i] = True
        while stack:
            node = stack[-1]
            if next_index[node] < len(graph[node]):
                neighbor = graph[node][next_index[node]]
                next_index[node] += 1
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
        if visited2[node]:
            continue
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
1. **Graph Construction**: The input is read and parsed into two adjacency lists: `graph` for the original directed graph and `rev_graph` for the reversed graph (edges in opposite direction).
2. **First DFS Pass**: 
   - Initialize a stack to manage DFS traversal and an array `next_index` to track the next neighbor to visit for each node.
   - For each unvisited node, perform DFS. Nodes are pushed onto the stack, and their neighbors are processed. Once all neighbors are processed, the node is popped from the stack and added to the `order` list (post-order).
3. **Second DFS Pass**:
   - Process nodes in reverse order of their finishing times from the first pass.
   - For each unvisited node, initiate DFS on the reversed graph. Each DFS traversal in this pass identifies a strongly connected component, and the count of such traversals is the answer.
4. **Output**: The count of SCCs is printed.

This approach efficiently counts the SCCs using two DFS passes, leveraging the properties of directed graphs and their reverses, ensuring optimal performance even for large inputs.