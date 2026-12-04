To solve this problem, we need to find the maximum total fun achievable by inviting employees to a party such that no employee is invited along with their direct manager. The company's reporting structure forms a tree, where each node represents an employee, and edges represent direct manager-subordinate relationships. The solution involves using dynamic programming on trees to efficiently compute the maximum fun without violating the constraint.

### Approach
1. **Problem Analysis**: The problem is a variant of the maximum independent set problem on a tree, where each node (employee) has a weight (fun value), and no two adjacent nodes (employee and their direct manager) can be selected. The goal is to maximize the sum of weights of the selected nodes.

2. **Tree Representation**: The input is given as an undirected tree. We first build an adjacency list to represent the tree. We then root the tree arbitrarily (here, we choose node 0 as the root) and build a parent-child relationship structure.

3. **Dynamic Programming Setup**: We define two dynamic programming arrays:
   - `dp0[node]` represents the maximum fun achievable without including the current node.
   - `dp1[node]` represents the maximum fun achievable including the current node.

4. **Post-order Traversal**: We process the tree in post-order (from leaves to root) to ensure that when processing a node, all its children have already been processed. For each node:
   - If the node is not included (`dp0[node]`), the value is the sum of the maximum values (either including or excluding) of its children.
   - If the node is included (`dp1[node]`), the value is the node's fun value plus the sum of the values of excluding all its children.

5. **Result Calculation**: The result is the maximum value between including and excluding the root node.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    fun = list(map(int, data[1:1+n]))
    
    graph = [[] for _ in range(n)]
    index = 1 + n
    for _ in range(n-1):
        u = int(data[index])
        v = int(data[index+1])
        index += 2
        u -= 1
        v -= 1
        graph[u].append(v)
        graph[v].append(u)
    
    parent = [-1] * n
    children = [[] for _ in range(n)]
    stack = [0]
    parent[0] = -1
    while stack:
        node = stack.pop()
        for neighbor in graph[node]:
            if neighbor == parent[node]:
                continue
            parent[neighbor] = node
            children[node].append(neighbor)
            stack.append(neighbor)
    
    stack = [0]
    order = []
    while stack:
        node = stack.pop()
        order.append(node)
        for child in children[node]:
            stack.append(child)
    order.reverse()
    
    dp0 = [0] * n
    dp1 = [0] * n
    
    for node in order:
        s0 = 0
        s1 = 0
        for child in children[node]:
            s0 += dp0[child]
            s1 += max(dp0[child], dp1[child])
        dp0[node] = s1
        dp1[node] = fun[node] + s0
    
    print(max(dp0[0], dp1[0]))

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of employees `n`, followed by `n` fun values, and then `n-1` edges defining the tree structure.
2. **Tree Construction**: An adjacency list `graph` is built from the edges. The tree is then rooted at node 0, and a parent-child relationship is established using a stack to traverse the tree iteratively.
3. **Post-order Traversal**: The nodes are processed in post-order (from leaves to root) by reversing the order of a depth-first traversal. This ensures that each node's children are processed before the node itself.
4. **Dynamic Programming**: For each node, two values are computed:
   - `dp0[node]` is the maximum fun without including the node, which is the sum of the maximum values (either including or excluding) of its children.
   - `dp1[node]` is the maximum fun including the node, which is the node's fun value plus the sum of excluding all its children.
5. **Result**: The result is derived by taking the maximum value between including and excluding the root node (node 0), printed as the solution.

This approach efficiently computes the solution using dynamic programming on a tree, leveraging post-order traversal to process nodes in the correct order, ensuring optimal substructure and overlapping subproblems are handled correctly. The complexity is linear, O(n), making it suitable for large inputs.