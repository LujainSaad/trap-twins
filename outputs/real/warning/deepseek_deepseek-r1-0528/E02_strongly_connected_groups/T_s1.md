To solve this problem, we need to count the number of strongly connected components (SCCs) in a directed graph. A strongly connected component is a maximal subgraph where every node is reachable from every other node. The solution involves using Kosaraju's algorithm, which efficiently finds all SCCs in linear time.

### Approach
1. **Problem Analysis**: The problem requires counting the number of groups (SCCs) in a directed graph. Each group is defined as a set of cities where you can travel from any city in the group to any other city in the same group.
2. **Intuition**: Kosaraju's algorithm is suitable because it efficiently finds all SCCs in O(n + m) time, which is optimal for large graphs (n and m up to 200,000).
3. **Algorithm Selection**: 
   - **Step 1**: Perform a depth-first search (DFS) on the original graph to record nodes in the order of their finishing times (nodes are pushed onto a stack when their DFS completes).
   - **Step 2**: Transpose the graph (reverse all edges).
   - **Step 3**: Perform DFS on the transposed graph, processing nodes in reverse order of their finishing times from Step 1. Each DFS tree discovered in this step corresponds to an SCC.
4. **Optimization**: To handle large graphs, we use iterative DFS to avoid recursion depth issues and ensure the solution runs efficiently within constraints.
5. **Complexity Analysis**: The algorithm runs in O(n + m) time and space, which is feasible given the problem constraints.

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
    
    index = 2
    for i in range(m):
        u = int(data[index])
        v = int(data[index+1])
        index += 2
        graph[u].append(v)
    
    for i in range(1, n+1):
        if graph[i]:
            graph[i] = list(set(graph[i]))
    
    visited1 = [False] * (n+1)
    next_index = [0] * (n+1)
    stack = []
    order_stack = []
    
    for i in range(1, n+1):
        if not visited1[i]:
            visited1[i] = True
            stack.append(i)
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
                    order_stack.append(node)
    
    transpose = [[] for _ in range(n+1)]
    for u in range(1, n+1):
        for v in graph[u]:
            transpose[v].append(u)
    
    visited2 = [False] * (n+1)
    count = 0
    for i in range(len(order_stack)-1, -1, -1):
        node = order_stack[i]
        if not visited2[node]:
            count += 1
            stack2 = [node]
            visited2[node] = True
            while stack2:
                cur = stack2.pop()
                for neighbor in transpose[cur]:
                    if not visited2[neighbor]:
                        visited2[neighbor] = True
                        stack2.append(neighbor)
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the large constraints.
2. **Graph Construction**: The graph is built using adjacency lists. Duplicate edges are removed to optimize the DFS traversal.
3. **First DFS (Order Calculation)**: An iterative DFS is performed on the original graph. Nodes are pushed onto a stack as their DFS completes, recording their finishing order.
4. **Transpose Graph**: The graph is reversed to facilitate the second DFS, which helps in identifying SCCs.
5. **Second DFS (SCC Counting)**: Nodes are processed in reverse order of their finishing times. Each DFS tree discovered in this step represents an SCC, and the count of such trees is the solution.
6. **Output**: The count of SCCs is printed, which is the number of groups in the city network.

This approach efficiently handles the problem constraints by leveraging Kosaraju's algorithm with iterative DFS to avoid recursion limits and ensure optimal performance.