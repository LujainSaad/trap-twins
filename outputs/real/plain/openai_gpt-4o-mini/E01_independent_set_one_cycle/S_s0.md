To solve the problem of maximizing the total fun at the office party while adhering to the constraint that no employee can be invited along with their direct manager, we can utilize a dynamic programming approach on trees. Here's a complete Python program that implements this solution:

```python
import sys
from collections import defaultdict

sys_input = sys.stdin.read
input = sys_input().splitlines

def main():
    # Read number of employees
    n = int(input()[0])
    
    # Read fun values
    fun = list(map(int, input()[1].split()))
    
    # Read the tree structure
    tree = defaultdict(list)
    for i in range(2, n + 1):
        u, v = map(int, input()[i - 1].split())
        tree[u - 1].append(v - 1)
        tree[v - 1].append(u - 1)
    
    # Dynamic programming arrays
    dp = [[0, 0] for _ in range(n)]  # dp[i][0] = max fun excluding i, dp[i][1] = max fun including i
    
    def dfs(node, parent):
        dp[node][1] = fun[node]  # If we include this node, start with its fun value
        for neighbor in tree[node]:
            if neighbor == parent:
                continue
            dfs(neighbor, node)
            dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])  # Max fun excluding this node
            dp[node][1] += dp[neighbor][0]  # If we include this node, we can only take the excluded fun from children
    
    # Start DFS from the root node (0)
    dfs(0, -1)
    
    # The answer is the maximum of including or excluding the root
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: We read all input at once and split it into lines. The first line gives the number of employees, the second line provides the fun values, and the subsequent lines define the manager-employee relationships.

2. **Tree Representation**: We use a `defaultdict` to represent the tree, where each employee points to their direct reports.

3. **Dynamic Programming Setup**: We create a `dp` list where `dp[i][0]` represents the maximum fun we can achieve excluding employee `i`, and `dp[i][1]` represents the maximum fun including employee `i`.

4. **Depth-First Search (DFS)**: We perform a DFS starting from the root (employee 0). For each employee:
   - If we include this employee, we can only add the fun from children who are not included (hence we take `dp[neighbor][0]`).
   - If we exclude this employee, we take the maximum fun from each child, whether they are included or excluded.

5. **Final Calculation**: The result is the maximum of including or excluding the root employee.

### Complexity:
- **Time Complexity**: O(n), since we visit each node once.
- **Space Complexity**: O(n), for the tree representation and the `dp` array.

This solution efficiently computes the maximum total fun while respecting the constraints of the problem.