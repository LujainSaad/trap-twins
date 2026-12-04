To solve the problem of maximizing the total fun at an office party while adhering to the constraint that no employee can be invited alongside their direct manager, we can utilize a dynamic programming approach on trees.

Here's a step-by-step breakdown of the solution:

1. **Tree Representation**: We will represent the company's hierarchy as a tree using an adjacency list. Each employee will be a node, and the reporting lines (manager-employee relationships) will form the edges.

2. **Dynamic Programming States**:
   - We will maintain two states for each employee:
     - `dp[node][0]`: Maximum fun if the employee `node` is not invited.
     - `dp[node][1]`: Maximum fun if the employee `node` is invited.
   
3. **Recursion with DFS**: We will perform a Depth-First Search (DFS) to compute the values of `dp[node][0]` and `dp[node][1]`:
   - If the employee is not invited (`dp[node][0]`), we can choose to either invite or not invite each of their children.
   - If the employee is invited (`dp[node][1]`), we cannot invite their direct children, so we only add the fun of the current employee and the maximum fun from the grandchildren.

4. **Final Calculation**: After processing all nodes, the result will be the maximum of inviting or not inviting the root employee.

Here is the complete Python program implementing the above logic:

```python
def max_fun(n, fun, edges):
    from collections import defaultdict
    
    # Build the tree
    tree = defaultdict(list)
    for u, v in edges:
        tree[u].append(v)
        tree[v].append(u)
    
    # DP arrays
    dp = [[0, 0] for _ in range(n + 1)]
    visited = [False] * (n + 1)
    
    def dfs(node):
        visited[node] = True
        dp[node][1] = fun[node - 1]  # fun is 0-indexed, node is 1-indexed
        
        for neighbor in tree[node]:
            if not visited[neighbor]:
                dfs(neighbor)
                dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])  # Not inviting this node
                dp[node][1] += dp[neighbor][0]  # Inviting this node, can't invite children
    
    # Start DFS from node 1 (assuming 1-indexed)
    dfs(1)
    
    # The answer is the maximum fun we can get from the root
    return max(dp[1][0], dp[1][1])

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

n = int(data[0])
fun = list(map(int, data[1].split()))
edges = [tuple(map(int, line.split())) for line in data[2:n + 1]]

# Get the result
result = max_fun(n, fun, edges)

# Print the result
print(result)
```

### Explanation of the Code:
- We read the number of employees and their respective fun values.
- We build the tree using an adjacency list.
- We define a DFS function that populates the `dp` array based on the rules discussed.
- Finally, we compute the maximum fun possible by comparing the two states of the root employee and print the result.

This approach efficiently computes the maximum fun in O(n) time, which is suitable given the constraints.