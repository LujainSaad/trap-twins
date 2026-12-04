To solve this problem, we need to count the number of strongly connected components (SCCs) in a directed graph. A strongly connected component is a subset of vertices where every vertex is reachable from every other vertex in the subset. The solution involves using Kosaraju's algorithm, which efficiently finds all SCCs in linear time.

### Approach
1. **Graph Representation**: Read the input and construct the directed graph using adjacency lists. To handle potential duplicate edges, we use sets for each node during the initial graph construction, which are later converted to lists.
2. **First DFS (Postorder Traversal)**: Perform an iterative depth-first search (DFS) on the original graph to record the finishing times of nodes. This involves maintaining a stack to simulate recursion and a next_index array to track the next neighbor to visit for each node. Nodes are added to a stack in postorder (after all their neighbors are processed).
3. **Transpose Graph Construction**: Construct the transpose of the original graph (reverse all edge directions) to facilitate the second DFS.
4. **Second DFS (SCC Counting)**: Perform another iterative DFS on the transpose graph, processing nodes in decreasing order of their finishing times from the first DFS. Each DFS tree discovered in this step corresponds to a strongly connected component. The count of these trees gives the number of SCCs.

### Solution Code
```python
import sys

def main():
    input = sys.stdin.readline
    n, m = map(int, input().split())
    graph_set = [set() for _ in range(n+1)]
    
    for _ in range(m):
        u, v = map(int, input().split())
        graph_set[u].add(v)
    
    graph = [list(graph_set[i]) for i in range(n+1)]
    
    transpose = [[] for _ in range(n+1)]
    for u in range(1, n+1):
        for v in graph[u]:
            transpose[v].append(u)
    
    visited1 = [False] * (n+1)
    next_index = [0] * (n+1)
    stack = []
    order_stack = []
    
    for i in range(1, n+1):
        if not visited1[i]:
            visited1[i] = True
            stack.append(i)
            while stack:
                u = stack[-1]
                if next_index[u] < len(graph[u]):
                    v = graph[u][next_index[u]]
                    next_index[u] += 1
                    if not visited1[v]:
                        visited1[v] = True
                        stack.append(v)
                else:
                    stack.pop()
                    order_stack.append(u)
    
    visited2 = [False] * (n+1)
    count = 0
    
    for i in range(len(order_stack)-1, -1, -1):
        node = order_stack[i]
        if not visited2[node]:
            count += 1
            stack2 = [node]
            visited2[node] = True
            while stack2:
                u = stack2.pop()
                for v in transpose[u]:
                    if not visited2[v]:
                        visited2[v] = True
                        stack2.append(v)
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Graph Construction**: The input is read and stored in adjacency lists using sets to avoid duplicate edges. Each set is then converted to a list for efficient access during DFS.
2. **First DFS (Postorder Traversal)**: An iterative DFS processes each node, marking visited nodes and tracking the next neighbor to visit. Nodes are added to `order_stack` in postorder (after processing all neighbors).
3. **Transpose Graph**: The transpose graph is built by reversing the direction of all edges in the original graph.
4. **Second DFS (SCC Counting)**: Nodes are processed from `order_stack` in reverse order (decreasing finishing times). For each unvisited node, a DFS on the transpose graph marks all reachable nodes as part of the same SCC. The count of such DFS invocations gives the number of SCCs.
This approach efficiently handles large graphs by using iterative DFS and linear-time operations, ensuring optimal performance for the given constraints.