To solve this problem, we need to find the maximum total population of villages where we can build guard towers such that no two adjacent villages (connected by a road) both have a tower. This problem is essentially the Maximum Weighted Independent Set (MWIS) problem for a tree, which can be efficiently solved using dynamic programming (DP) on trees.

### Approach
1. **Problem Analysis**: The problem involves selecting a subset of villages (nodes) in a tree such that no two selected villages are adjacent. The goal is to maximize the sum of the populations (weights) of the selected villages. The tree structure ensures there are no cycles, simplifying the problem compared to a general graph.
2. **Dynamic Programming on Trees**: We use a DP approach where each node has two states:
   - **dp0[u]**: The maximum sum achievable in the subtree rooted at `u` if `u` is not selected.
   - **dp1[u]**: The maximum sum achievable in the subtree rooted at `u` if `u` is selected.
3. **State Transitions**:
   - If `u` is selected (`dp1[u]`), we cannot select any of its children. Thus, `dp1[u]` is the population of `u` plus the sum of `dp0[v]` for all children `v` of `u`.
   - If `u` is not selected (`dp0[u]`), we can choose to select or not select each child `v`. Thus, `dp0[u]` is the sum of `max(dp0[v], dp1[v])` for all children `v` of `u`.
4. **Tree Processing**: We process the tree from the leaves up to the root. This is efficiently done using a BFS approach where nodes are processed in topological order (leaves first, then their parents, etc.), ensuring that when processing a node, all its children have already been processed.
5. **Result Extraction**: The solution for the entire tree is the maximum of `dp0[root]` and `dp1[root]`.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    w = list(map(int, data[1:1+n]))
    graph = [[] for _ in range(n)]
    idx = 1 + n
    for i in range(n-1):
        u = int(data[idx])
        v = int(data[idx+1])
        idx += 2
        u -= 1
        v -= 1
        graph[u].append(v)
        graph[v].append(u)
    
    parent = [-1] * n
    children = [[] for _ in range(n)]
    stack = [0]
    parent[0] = -1
    while stack:
        u = stack.pop()
        for v in graph[u]:
            if v == parent[u]:
                continue
            parent[v] = u
            children[u].append(v)
            stack.append(v)
    
    dp0 = [0] * n
    dp1 = [0] * n
    for i in range(n):
        dp1[i] = w[i]
    
    unprocessed = [len(children[i]) for i in range(n)]
    q = deque()
    for i in range(n):
        if unprocessed[i] == 0:
            q.append(i)
            
    while q:
        u = q.popleft()
        p = parent[u]
        if p != -1:
            dp0[p] += max(dp0[u], dp1[u])
            dp1[p] += dp0[u]
            unprocessed[p] -= 1
            if unprocessed[p] == 0:
                q.append(p)
                
    print(max(dp0[0], dp1[0]))

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of villages `n`, followed by the populations of the villages, and then the edges defining the tree.
2. **Building the Tree**: The tree is represented as an adjacency list. We then perform a DFS (using a stack) starting from the root (village 0) to establish parent-child relationships.
3. **Dynamic Programming Initialization**: Arrays `dp0` and `dp1` are initialized. `dp1` is set to the population of each village initially, representing the base case where the village is selected.
4. **Processing Nodes**: Nodes are processed in topological order (leaves first) using a queue. For each node `u`, if it is a leaf, it is added to the queue. For each node processed, we update its parent's DP values:
   - If `u` is not selected, the parent can either select or not select its children (`max(dp0[u], dp1[u])`).
   - If `u` is selected, the parent must not select `u` (so we add `dp0[u]` to the parent's `dp1`).
5. **Result Calculation**: After processing all nodes, the result is the maximum value between `dp0[0]` (root not selected) and `dp1[0]` (root selected).

This approach efficiently computes the maximum population coverage by leveraging dynamic programming on a tree structure, ensuring optimal performance even for large inputs.