To solve the problem of counting the number of distinct paths from the top-left corner to the bottom-right corner of a grid while avoiding blocked cells, we can use dynamic programming. The approach involves creating a 2D array to keep track of the number of ways to reach each cell in the grid.

Here's a step-by-step breakdown of the solution:

1. **Initialization**: We will create a 2D list `dp` where `dp[i][j]` represents the number of ways to reach cell `(i, j)`. The starting cell `(1, 1)` will be initialized to 1 since there's one way to be at the start.

2. **Blocked Cells**: We will mark the blocked cells in our `dp` array by setting their values to 0, indicating that they cannot be traversed.

3. **Dynamic Programming Transition**: For each cell `(i, j)`, if it's not blocked, the number of ways to reach it can be computed as the sum of the ways to reach the cell directly above it `(i-1, j)` and the cell directly to the left of it `(i, j-1)`. This is because we can only move down or right.

4. **Modulo Operation**: Since the number of paths can be large, we will take results modulo \(10^9 + 7\).

5. **Final Output**: The value at `dp[h][w]` will give us the total number of distinct paths from the top-left to the bottom-right corner of the grid.

Here's the complete Python program implementing the above logic:

```python
def count_paths(h, w, k, blocked_cells):
    MOD = 10**9 + 7
    
    # Create a 2D dp array initialized to 0
    dp = [[0] * (w + 1) for _ in range(h + 1)]
    
    # Starting point
    dp[1][1] = 1
    
    # Mark blocked cells
    for r, c in blocked_cells:
        dp[r][c] = -1  # Use -1 to mark blocked cells
    
    # Fill the dp array
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if dp[i][j] == -1:
                continue  # Skip blocked cells
            if i > 1 and dp[i - 1][j] != -1:
                dp[i][j] += dp[i - 1][j]
            if j > 1 and dp[i][j - 1] != -1:
                dp[i][j] += dp[i][j - 1]
            dp[i][j] %= MOD  # Take modulo at each step
    
    # The answer is the number of ways to reach the bottom-right corner
    return dp[h][w]

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

# First line contains h, w, k
h, w, k = map(int, data[0].split())
blocked_cells = [tuple(map(int, line.split())) for line in data[1:k + 1]]

# Get the result
result = count_paths(h, w, k, blocked_cells)

# Print the result
print(result)
```

### Explanation of the Code:
- We read the dimensions of the grid and the blocked cells.
- We initialize a `dp` table to keep track of the number of paths to each cell.
- We iterate through the grid, updating the number of paths based on the cells above and to the left, while skipping blocked cells.
- Finally, we print the number of distinct paths to the bottom-right corner of the grid. 

This approach efficiently computes the result in \(O(h \times w)\) time, which is feasible given the constraints.