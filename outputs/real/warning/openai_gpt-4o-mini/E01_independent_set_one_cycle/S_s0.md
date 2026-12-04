To solve the problem of maximizing the total fun at an office party while adhering to the constraint that no employee can be invited alongside their direct manager, we can utilize a dynamic programming approach on trees.

Here's a step-by-step breakdown of the solution:

1. **Tree Representation**: We will represent the company's hierarchy as a tree using an adjacency list. Each employee is a node, and the reporting lines (manager-employee relationships) are the edges.

2. **Dynamic Programming States**:
   - For each employee (node), we will maintain two states:
     - `dp[node][0]`: Maximum fun if the employee is NOT invited.
     - `dp[node][1]`: Maximum fun if the employee IS invited.
   - The relationship between these states will be defined as follows:
     - If the employee is invited (`dp[node][1]`), then none of their direct reports can be invited.
     - If the employee is not invited (`dp[node][0]`), then we can choose to invite or not invite each of their direct reports to maximize the fun.

3. **Depth-First Search (DFS)**: We will perform a DFS traversal of the tree to compute the `dp` values for each employee starting from the root (which can be any node, typically node 1).

4. **Final Calculation**: The result will be the maximum of inviting or not inviting the root employee.

Here is the complete Python code implementing the above logic:

```python
def main():
    import sys
    from collections import defaultdict
    
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    fun = list(map(int, data[1].split()))
    
    # Create adjacency list for the tree
    tree = defaultdict(list)
    
    for i in range(2, n + 1):
        u, v = map(int, data[i].split())
        tree[u - 1].append(v - 1)
        tree[v - 1].append(u - 1)
    
    # DP array
    dp = [[0, 0] for _ in range(n)]
    
    def dfs(node, parent):
        dp[node][1] = fun[node]  # If we invite this employee
        dp[node][0] = 0           # If we do not invite this employee
        
        for neighbor in tree[node]:
            if neighbor == parent:
                continue
            dfs(neighbor, node)
            dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])
            dp[node][1] += dp[neighbor][0]  # If we invite this node, we can only take the non-invited fun from children
    
    # Start DFS from node 0 (1st employee)
    dfs(0, -1)
    
    # The answer is the maximum fun we can get from the root node
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and construct the tree using an adjacency list.
- We define a `dfs` function that computes the `dp` values recursively.
- The `dp` values are updated based on whether the current employee is invited or not.
- Finally, we print the maximum fun possible by either inviting or not inviting the root employee.

This approach efficiently computes the result in O(n) time, which is suitable given the constraints of the problem.