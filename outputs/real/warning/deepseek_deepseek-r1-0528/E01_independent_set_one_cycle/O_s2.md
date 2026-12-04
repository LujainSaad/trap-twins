To solve this problem, we need to maximize the total population of villages where guard towers are placed such that no two adjacent villages (connected by a road) both have a tower. The problem reduces to finding the maximum independent set in a tree, where each node has a weight (population), and no two selected nodes are adjacent.

### Approach
1. **Problem Analysis**: The problem involves selecting a subset of nodes (villages) in a tree such that no two selected nodes are adjacent, and the sum of their weights (populations) is maximized. This is a classic problem known as the maximum weighted independent set on a tree.
2. **Tree Representation**: The villages and roads form a tree (connected acyclic graph). We represent this tree using an adjacency list.
3. **Dynamic Programming (DP) Setup**: We use dynamic programming to solve the problem efficiently. For each node `u`, we define two states:
   - `dp0[u]`: The maximum sum of populations in the subtree rooted at `u` when `u` is not selected.
   - `dp1[u]`: The maximum sum of populations in the subtree rooted at `u` when `u` is selected.
4. **DP Transitions**:
   - If `u` is selected (`dp1[u]`), we cannot select any of its children. Thus, `dp1[u]` is the weight of `u` plus the sum of `dp0[v]` for all children `v` of `u`.
   - If `u` is not selected (`dp0[u]`), we can either select or not select each child `v`. Thus, `dp0[u]` is the sum of `max(dp0[v], dp1[v])` for all children `v` of `u`.
5. **Tree Traversal**: We perform a post-order traversal (from leaves to root) to compute `dp0` and `dp1` for each node. This ensures that when processing a node, all its children have already been processed.
6. **Result Extraction**: The solution is the maximum value between `dp0[root]` and `dp1[root]`.

### Solution Code
```python
import sys

def main():
    n = int(sys.stdin.readline().strip())
    weights = list(map(int, sys.stdin.readline().split()))
    graph = [[] for _ in range(n)]
    for _ in range(n-1):
        u, v = map(int, sys.stdin.readline().split())
        u -= 1
        v -= 1
        graph[u].append(v)
        graph[v].append(u)
    
    parent = [-1] * n
    children = [[] for _ in range(n)]
    stack = [0]
    parent[0] = -1
    order = []
    while stack:
        u = stack.pop()
        order.append(u)
        for v in graph[u]:
            if v == parent[u]:
                continue
            parent[v] = u
            children[u].append(v)
            stack.append(v)
    
    rev_order = order[::-1]
    dp0 = [0] * n
    dp1 = [0] * n
    
    for u in rev_order:
        dp1[u] = weights[u]
        for v in children[u]:
            dp0[u] += max(dp0[v], dp1[v])
            dp1[u] += dp0[v]
    
    print(max(dp0[0], dp1[0]))

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input consists of the number of villages `n`, their populations, and the roads connecting them. The roads form a tree structure.
2. **Tree Construction**: The villages and roads are stored in an adjacency list `graph`.
3. **Tree Traversal**: Using a stack, we perform a depth-first search (DFS) starting from village 0 (root) to build a parent-child relationship and determine the processing order (`order`). The reverse of this order (`rev_order`) ensures we process leaves before their parents.
4. **Dynamic Programming**: For each node `u` in `rev_order`:
   - **If `u` is selected (`dp1[u]`)**: Add the population of `u` and the sum of `dp0[v]` (since children cannot be selected).
   - **If `u` is not selected (`dp0[u]`)**: Sum the maximum of `dp0[v]` or `dp1[v]` for each child `v` (since children can be either selected or not).
5. **Result Calculation**: The solution is the maximum value between `dp0[0]` (root not selected) and `dp1[0]` (root selected), representing the maximum population coverage under the given constraints.

This approach efficiently computes the solution using dynamic programming on a tree, leveraging post-order traversal to process nodes from leaves to root, ensuring optimal substructure and overlapping subproblems are handled correctly. The complexity is linear, O(n), making it suitable for large inputs.