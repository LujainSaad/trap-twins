To solve this problem, we need to find the maximum total population of villages where we can build guard towers such that no two adjacent villages (connected by a road) both have a tower. This problem is essentially the Maximum Weight Independent Set problem for a tree, which can be efficiently solved using dynamic programming (DP).

### Approach
1. **Problem Analysis**: The problem involves selecting a subset of villages (nodes) in a tree structure such that no two selected villages are adjacent. The goal is to maximize the sum of the populations (weights) of the selected villages.
2. **Tree Representation**: The villages and roads form a tree, meaning the graph is connected and acyclic. We can root the tree arbitrarily (here, we root it at node 0) to facilitate a DP approach.
3. **Dynamic Programming Setup**: We use two DP arrays:
   - `dp0[u]` stores the maximum sum achievable in the subtree rooted at `u` without selecting `u`.
   - `dp1[u]` stores the maximum sum achievable in the subtree rooted at `u` when `u` is selected.
4. **DP Transitions**:
   - If we select node `u`, we cannot select any of its children. Thus, `dp1[u]` is the sum of `u`'s population and the sum of `dp0[v]` for all children `v` of `u`.
   - If we do not select node `u`, we can choose to either select or not select each child `v`. Thus, `dp0[u]` is the sum of `max(dp0[v], dp1[v])` for all children `v` of `u`.
5. **Processing Order**: We process nodes from leaves to the root (post-order traversal) to ensure that when processing a node, all its children have already been processed.
6. **Result Extraction**: The solution is the maximum value between `dp0[root]` and `dp1[root]`.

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
    w_list = list(map(int, data[1:1+n]))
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
    q = deque([0])
    parent[0] = -1
    order = [0]
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v == parent[u]:
                continue
            parent[v] = u
            children[u].append(v)
            q.append(v)
            order.append(v)
    
    dp0 = [0] * n
    dp1 = [0] * n
    
    for i in range(len(order)-1, -1, -1):
        u = order[i]
        dp1[u] = w_list[u]
        dp0[u] = 0
        for v in children[u]:
            dp1[u] += dp0[v]
            dp0[u] += max(dp0[v], dp1[v])
    
    print(max(dp0[0], dp1[0]))

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of villages `n`, followed by the populations of the villages, and then the roads connecting them.
2. **Tree Construction**: The tree is represented as an adjacency list. Each node's children are identified by performing a BFS starting from the root (node 0), which also establishes the parent-child relationships.
3. **Dynamic Programming Processing**: Nodes are processed in reverse order (from leaves to root). For each node `u`:
   - `dp1[u]` is initialized to the population of `u` plus the sum of `dp0[v]` for all children `v` (since selecting `u` prevents selecting any child).
   - `dp0[u]` is the sum of the maximum values of `dp0[v]` or `dp1[v]` for all children `v` (since not selecting `u` allows flexibility in selecting children).
4. **Result Calculation**: The result is the maximum value between `dp0[0]` (root not selected) and `dp1[0]` (root selected), representing the maximum total population achievable under the given constraints.

This approach efficiently computes the solution using dynamic programming on a tree, leveraging post-order traversal to ensure correct dependency handling. The complexity is linear, O(n), making it suitable for large inputs.