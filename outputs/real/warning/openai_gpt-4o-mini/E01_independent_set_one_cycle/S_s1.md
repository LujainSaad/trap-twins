To solve the problem of maximizing the total fun at an office party while adhering to the constraint that no employee can be invited alongside their direct manager, we can utilize a dynamic programming approach on trees.

Here's a step-by-step breakdown of the solution:

1. **Tree Representation**: We will represent the company's hierarchy as a tree using an adjacency list. Each employee is a node, and the reporting lines (manager-subordinate relationships) are the edges.

2. **Dynamic Programming States**:
   - We will maintain two states for each employee:
     - `dp[node][0]`: The maximum fun we can achieve if we do not invite this employee.
     - `dp[node][1]`: The maximum fun we can achieve if we do invite this employee.

3. **Recursion with DFS**: We will perform a depth-first search (DFS) to compute the values of `dp[node][0]` and `dp[node][1]` for each employee:
   - If we do not invite the employee, we can invite any of their subordinates.
   - If we do invite the employee, we cannot invite their direct subordinates.

4. **Base Case**: For leaf nodes (employees with no subordinates), the values are straightforward:
   - If invited, the fun is simply their fun value.
   - If not invited, the fun is zero.

5. **Final Calculation**: After processing all nodes, the result will be the maximum of inviting or not inviting the root employee.

Here's the complete Python program implementing the above logic:

```python
def main():
    import sys
    from collections import defaultdict
    
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    fun_values = list(map(int, data[1].split()))
    
    # Build the tree
    tree = defaultdict(list)
    for i in range(2, n + 1):
        u, v = map(int, data[i].split())
        tree[u - 1].append(v - 1)
        tree[v - 1].append(u - 1)
    
    # DP arrays
    dp = [[0, 0] for _ in range(n)]
    visited = [False] * n
    
    def dfs(node):
        visited[node] = True
        dp[node][1] = fun_values[node]  # If we invite this employee
        dp[node][0] = 0  # If we do not invite this employee
        
        for neighbor in tree[node]:
            if not visited[neighbor]:
                dfs(neighbor)
                dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])  # Max of inviting or not inviting the neighbor
                dp[node][1] += dp[neighbor][0]  # If we invite this node, we cannot invite the neighbor
    
    # Start DFS from the root (employee 1, which is index 0)
    dfs(0)
    
    # The result is the maximum fun we can get from the root
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and construct the tree using an adjacency list.
- We define a DFS function that computes the `dp` values for each employee.
- Finally, we print the maximum fun that can be achieved by either inviting or not inviting the root employee.

### Complexity:
- The time complexity of this solution is O(n), where n is the number of employees, due to the single traversal of the tree.
- The space complexity is also O(n) for storing the tree and the DP states. 

This approach efficiently computes the maximum fun while respecting the constraints of the problem.