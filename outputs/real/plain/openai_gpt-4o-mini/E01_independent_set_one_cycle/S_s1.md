To solve the problem of maximizing the total fun at the office party while adhering to the constraint that no employee can be invited alongside their direct manager, we can utilize a dynamic programming approach on trees.

Here's a step-by-step breakdown of the solution:

1. **Tree Representation**: We will represent the company's hierarchy as a tree using an adjacency list. Each employee will be a node, and the reporting lines (manager-employee relationships) will form edges.

2. **Dynamic Programming States**:
   - We will maintain two states for each employee:
     - `dp[node][0]`: Maximum fun if the employee `node` is not invited.
     - `dp[node][1]`: Maximum fun if the employee `node` is invited.
   
3. **Recursion with DFS**: We will perform a depth-first search (DFS) to compute the values of `dp` for each employee:
   - If an employee is invited (`dp[node][1]`), their direct manager cannot be invited, so we can only add the fun of the employee and the maximum fun of all their subordinates when they are not invited.
   - If an employee is not invited (`dp[node][0]`), we can choose to either invite or not invite each of their subordinates, taking the maximum of both options.

4. **Final Calculation**: After processing all employees, the result will be the maximum of inviting or not inviting the root employee.

Here is the complete Python program implementing the above logic:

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
    
    # DP arrays
    dp = [[0, 0] for _ in range(n)]
    
    def dfs(node, parent):
        dp[node][0] = 0  # Not inviting this node
        dp[node][1] = fun[node]  # Inviting this node
        
        for neighbor in tree[node]:
            if neighbor == parent:
                continue
            dfs(neighbor, node)
            dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])
            dp[node][1] += dp[neighbor][0]
    
    # Start DFS from the root (considering 0 as the root)
    dfs(0, -1)
    
    # The result is the maximum fun we can get from the root
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and construct the tree using an adjacency list.
- We define a `dfs` function that computes the `dp` values for each employee recursively.
- Finally, we print the maximum fun that can be achieved by either inviting or not inviting the root employee.

### Complexity:
- The time complexity is O(n) since we visit each node once.
- The space complexity is also O(n) for storing the tree and the `dp` arrays. 

This solution efficiently handles the constraints provided in the problem statement.