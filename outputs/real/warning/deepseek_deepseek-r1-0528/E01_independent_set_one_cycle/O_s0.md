
To solve this problem, we need to find the maximum total population of villages where we can build guard towers such that no two adjacent villages (connected by a road) both have a tower. The problem is essentially the maximum weighted independent set problem on a tree, which can be efficiently solved using dynamic programming (DP).

### Approach
1. **Problem Analysis**: The problem involves selecting a subset of villages (nodes in a tree) such that no two selected villages are adjacent. The goal is to maximize the sum of the populations of the selected villages. The tree structure ensures there are no cycles, simplifying the problem compared to a general graph.
2. **Tree Representation**: Represent the villages and roads as an undirected tree. We root the tree arbitrarily (here, at node 0) to facilitate a bottom-up DP approach.
3. **Dynamic Programming Setup**: 
   - **dp0[u]**: Maximum population sum for the subtree rooted at `u` when `u` does **not** have a tower.
   - **dp1[u]**: Maximum population sum for the subtree rooted at `u` when `u` **has** a tower.
4. **Transitions**:
   - If `u` has a tower, its children cannot have towers. Thus, `dp1[u] = population[u] + sum(dp0[v] for all children v of u)`.
   - If `u` does not have a tower, its children can either have towers or not. Thus, `dp0[u] = sum(max(dp0[v], dp1[v]) for all children v of u)`.
5. **Processing Order**: Process nodes from leaves to the root (post-order traversal) to ensure that when processing a node, all its children have already been processed.
6. **Result Extraction**: The answer is the maximum value between `dp0[root]` and `dp1[root]`.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    
    n = int(data[0])
    w = list(map(int, data[1:1+n]))
    
    graph = [[] for _ in range(n)]
    index = 1 + n
    for _ in range(n-1):
        u = int(data[index]) - 1
        v = int(data[index+1]) - 1
        index += 2
        graph[u].append(v)
        graph[v].append(u)
    
    parent = [-1] * n
    children = [[] for _ in range(n)]
    q1 = deque([0])
    while q1:
        u = q1.popleft()
        for v in graph[u]:
            if v == parent[u]:
                continue
            parent[v] = u
            children[u].append(v)
            q1.append(v)
    
    dp0 = [0] * n
    dp1 = [w[i] for i in range(n)]
    remaining = [len(children[i]) for i in range(n)]
    q2 = deque()
    for i in range(n):
        if remaining[i] == 0:
            q2.append(i)
            
    while q2:
        u = q2.popleft()
        p = parent[u]
        if p != -1:
            dp0[p] += max(dp0[u], dp1[u])
            dp1[p] += dp0[u]
            remaining[p] -= 1
            if remaining[p] == 0:
                q2.append(p)
                
    print(max(dp0[0], dp1[0]))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of villages `n`, followed by the populations of the villages, and then the roads connecting them.
2. **Tree Construction**: The tree is built using an adjacency list. The tree is rooted at node 0, and parent-child relationships are established via a BFS traversal.
3. **Dynamic Programming Initialization**: Two arrays, `dp0` and `dp1`, are initialized. `dp0` tracks the maximum sum without selecting the current node, and `dp1` tracks the sum when the current node is selected.
4. **Processing Nodes**: Nodes are processed from leaves to the root. For each node, if it's a leaf, it's directly added to the queue. For each node processed, its parent's DP values are updated based on whether the current node is selected or not.
5. **Result Calculation**: The result is derived by taking the maximum value between `dp0[0]` (root not selected) and `dp1[0]` (root selected), representing the maximum possible population sum under the given constraints.

This approach efficiently computes the solution using dynamic programming on a tree, leveraging BFS for tree construction and processing nodes in a bottom-up manner to ensure optimal substructure properties are met. The complexity is linear, O(n), making it suitable for large inputs.