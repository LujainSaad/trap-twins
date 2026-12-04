To solve this problem, we need to find the maximum total fun achievable by inviting employees to a party such that no employee is invited along with their direct manager. The reporting structure forms a tree, and we need to select a subset of nodes (employees) where no two adjacent nodes (employee and their direct manager) are selected. This is a classic tree-based dynamic programming problem known as the "Tree Independent Set" problem.

### Approach
1. **Tree Representation**: The employees and their reporting lines form a tree. We represent this tree using an adjacency list.
2. **Tree Rooting**: We arbitrarily root the tree at node 0 (or any chosen node) to facilitate processing. Using BFS, we traverse the tree to establish parent-child relationships.
3. **Dynamic Programming Setup**: We define two arrays, `dp0` and `dp1`, where:
   - `dp0[u]` represents the maximum fun achievable from the subtree rooted at `u` without including `u`.
   - `dp1[u]` represents the maximum fun achievable from the subtree rooted at `u` including `u`.
4. **Leaf Processing**: Initialize `dp1[u]` with the fun value of node `u` for all nodes. For leaf nodes, `dp0[u]` remains 0 since no children exist.
5. **Bottom-Up Processing**: Process nodes from leaves to the root. For each node `u`:
   - **Including `u`**: Add the fun value of `u` and the sum of `dp0[v]` for all children `v` (since children cannot be included if `u` is included).
   - **Excluding `u`**: Sum the maximum of `dp0[v]` and `dp1[v]` for all children `v` (since children can be either included or excluded).
6. **Result Calculation**: The result is the maximum value between `dp0[root]` and `dp1[root]`, representing the maximum fun achievable by either including or excluding the root node.

### Solution Code
```python
import collections

def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    f_list = list(map(int, data[1:1+n]))
    
    graph = [[] for _ in range(n)]
    index = 1 + n
    for i in range(n-1):
        u = int(data[index]); v = int(data[index+1]); index += 2
        u -= 1
        v -= 1
        graph[u].append(v)
        graph[v].append(u)
    
    parent = [-1] * n
    children = [[] for _ in range(n)]
    visited = [False] * n
    queue = collections.deque([0])
    visited[0] = True
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if not visited[v]:
                visited[v] = True
                parent[v] = u
                children[u].append(v)
                queue.append(v)
                
    deg = [len(children[i]) for i in range(n)]
    
    dp0 = [0] * n
    dp1 = [0] * n
    for i in range(n):
        dp1[i] = f_list[i]
        
    q = collections.deque()
    for i in range(n):
        if deg[i] == 0:
            q.append(i)
            
    while q:
        u = q.popleft()
        p = parent[u]
        if p != -1:
            deg[p] -= 1
            if deg[p] == 0:
                q.append(p)
                
        for v in children[u]:
            dp1[u] += dp0[v]
            dp0[u] += max(dp0[v], dp1[v])
            
    print(max(dp0[0], dp1[0]))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Input Parsing**: The input is read and parsed into the number of employees `n`, their fun values `f_list`, and the edges representing the reporting lines.
2. **Tree Construction**: An adjacency list `graph` is built to represent the tree structure of employees.
3. **Tree Rooting**: Using BFS starting from node 0, the tree is traversed to establish parent-child relationships, stored in the `parent` and `children` arrays.
4. **Degree Calculation**: The `deg` array is initialized to store the number of children each node has.
5. **Dynamic Programming Initialization**: Arrays `dp0` and `dp1` are initialized. `dp1` is set to the fun values of each node initially.
6. **Leaf Processing**: Nodes with no children (leaves) are added to a queue for processing.
7. **Bottom-Up Processing**: Nodes are processed from leaves to the root. For each node:
   - If included (`dp1[u]`), add the node's fun value and the sum of `dp0` values of its children.
   - If excluded (`dp0[u]`), sum the maximum values from including or excluding each child.
8. **Result**: The maximum value between including or excluding the root node (`dp0[0]` and `dp1[0]`) is printed as the result.

This approach efficiently computes the maximum fun by leveraging dynamic programming on a tree structure, ensuring optimal substructure and overlapping subproblems are handled correctly. The complexity is linear, O(n), making it suitable for large inputs.