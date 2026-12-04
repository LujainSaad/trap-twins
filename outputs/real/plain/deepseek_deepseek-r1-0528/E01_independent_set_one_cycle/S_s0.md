To solve this problem, we need to find the maximum total fun achievable by inviting employees to a party such that no employee is invited along with their direct manager. The reporting structure forms a tree, where each employee (node) has exactly one manager (parent) except the root (CEO). 

### Approach
1. **Problem Analysis**: The problem reduces to finding the maximum independent set in a tree, where no two adjacent nodes (employee and their direct manager) are selected. The independent set with the maximum sum of node values (fun factors) is the solution.
2. **Tree Representation**: The input is an undirected tree. We convert it into a directed tree by arbitrarily rooting it at node 0 (the CEO). This helps in traversing the tree from leaves to root.
3. **Dynamic Programming (DP) Setup**: For each node, we define two states:
   - `dp0[node]`: Maximum fun achievable without including the node.
   - `dp1[node]`: Maximum fun achievable including the node.
4. **DP Transitions**:
   - **Including the node (`dp1[node]`)**: The node's fun factor plus the sum of `dp0` values of all its children (since we cannot include any direct subordinates).
   - **Excluding the node (`dp0[node]`)**: The sum of the maximum values between `dp0` and `dp1` for each child (since children can be included or excluded freely).
5. **Post-order Traversal**: We process nodes from leaves to root (post-order) to ensure that when processing a node, all its children have already been processed.
6. **Result Extraction**: The result is the maximum value between `dp0` and `dp1` for the root node.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    fun_list = list(map(int, data[1:1+n]))
    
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
    
    stack = [0]
    order = []
    while stack:
        u = stack.pop()
        order.append(u)
        for v in children[u]:
            stack.append(v)
    order.reverse()
    
    dp0 = [0] * n
    dp1 = [0] * n
    
    for node in order:
        dp1[node] = fun_list[node]
        for child in children[node]:
            dp0[node] += max(dp0[child], dp1[child])
            dp1[node] += dp0[child]
            
    print(max(dp0[0], dp1[0]))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Input Reading**: The input is read all at once for efficiency, especially given the constraints. The first value is `n` (number of employees), followed by the fun factors of each employee, and then `n-1` edges defining the reporting structure.
2. **Tree Construction**: The undirected tree is converted into a directed tree by rooting it at node 0. This involves building an adjacency list and then using a stack to establish parent-child relationships.
3. **Post-order Traversal**: Nodes are processed from leaves to root (post-order) to ensure that children are processed before their parents. This is achieved by reversing the order obtained from a depth-first search (DFS).
4. **Dynamic Programming**: For each node in the reversed order:
   - **Including the node**: The node's fun factor plus the sum of excluded states (`dp0`) of its children.
   - **Excluding the node**: The sum of the maximum values between included and excluded states (`dp0` and `dp1`) of its children.
5. **Result Calculation**: The maximum value between the included and excluded states of the root node (node 0) gives the solution.

This approach efficiently computes the maximum fun by leveraging dynamic programming on a tree structure, ensuring optimal substructure and overlapping subproblems are handled correctly. The complexity is linear, O(n), making it suitable for large inputs.