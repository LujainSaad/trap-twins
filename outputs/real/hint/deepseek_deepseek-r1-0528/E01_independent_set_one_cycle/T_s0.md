
To solve this problem, we need to find the maximum total population of villages where we can build guard towers such that no two adjacent villages (connected by a road) both have a tower. The villages form a connected graph with exactly one cycle, which simplifies the problem compared to a general graph.

### Approach
1. **Problem Analysis**: The problem is a variation of the maximum weighted independent set (MWIS) problem for a unicyclic graph (a connected graph with exactly one cycle). The solution involves breaking the cycle to convert the graph into a tree and then solving the MWIS problem for the tree under specific constraints.
2. **Cycle Detection**: The first step is to detect the cycle in the graph. This is done using a DFS traversal where we look for a back edge (an edge connecting a node to an ancestor in the DFS tree). Once detected, we remove one edge from the cycle to break it, converting the graph into a tree.
3. **Tree Conversion**: After removing the edge, the graph becomes a tree. We then build a tree structure from this graph, rooted at an arbitrary node (node 0 in this case).
4. **Dynamic Programming on Tree**: We use dynamic programming to solve the MWIS problem on the tree. The DP state for each node `u` is:
   - `dp0[u]`: Maximum independent set sum for the subtree rooted at `u` when `u` is not included.
   - `dp1[u]`: Maximum independent set sum for the subtree rooted at `u` when `u` is included.
5. **Handling the Cycle Constraint**: Since the original graph had a cycle, we need to ensure that the two endpoints of the removed edge are not both included in the independent set. We solve the problem twice:
   - Once by forcing the first endpoint of the removed edge to be excluded.
   - Once by forcing the second endpoint to be excluded.
6. **Result Calculation**: The maximum result from the two solutions (with constraints) gives the answer for the original problem.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    w = list(map(int, data[1:1+n]))
    
    graph = [[] for _ in range(n)]
    index = 1 + n
    for i in range(n):
        u = int(data[index]); v = int(data[index+1]); index += 2
        u -= 1; v -= 1
        graph[u].append(v)
        graph[v].append(u)
    
    parent = [-1] * n
    depth = [-1] * n
    stack = [0]
    depth[0] = 0
    u_remove = -1
    v_remove = -1
    found_cycle = False
    while stack and not found_cycle:
        uu = stack.pop()
        for vv in graph[uu]:
            if vv == parent[uu]:
                continue
            if depth[vv] == -1:
                parent[vv] = uu
                depth[vv] = depth[uu] + 1
                stack.append(vv)
            else:
                u_remove = uu
                v_remove = vv
                found_cycle = True
                break
                
    if not found_cycle:
        print(0)
        return

    graph_without_uv = [[] for _ in range(n)]
    for i in range(n):
        for neighbor in graph[i]:
            if (i == u_remove and neighbor == v_remove) or (i == v_remove and neighbor == u_remove):
                continue
            graph_without_uv[i].append(neighbor)
            
    parent_arr = [-1] * n
    children_arr = [[] for _ in range(n)]
    stack = [0]
    visited = [False] * n
    visited[0] = True
    while stack:
        uu = stack.pop()
        for vv in graph_without_uv[uu]:
            if vv == parent_arr[uu]:
                continue
            parent_arr[vv] = uu
            children_arr[uu].append(vv)
            visited[vv] = True
            stack.append(vv)
            
    out_degree = [len(children_arr[i]) for i in range(n)]
    q = deque()
    for i in range(n):
        if out_degree[i] == 0:
            q.append(i)
            
    order = []
    while q:
        uu = q.popleft()
        order.append(uu)
        p = parent_arr[uu]
        if p != -1:
            out_degree[p] -= 1
            if out_degree[p] == 0:
                q.append(p)
                
    def solve_case(constraint_node):
        dp0 = [0] * n
        dp1 = [0] * n
        for node in order:
            dp0[node] = 0
            dp1[node] = w[node]
            for child in children_arr[node