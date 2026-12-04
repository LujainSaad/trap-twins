To solve the problem of counting the number of distinct paths from the top-left corner to the bottom-right corner of a grid while avoiding blocked cells, we can use dynamic programming. The approach involves creating a 2D list (or array) to store the number of ways to reach each cell in the grid.

Here's a step-by-step breakdown of the solution:

1. **Initialization**: We will create a 2D list `dp` where `dp[i][j]` will represent the number of ways to reach cell `(i, j)`.

2. **Base Case**: The starting cell `(1, 1)` (or `(0, 0)` in zero-indexed terms) is initialized to 1 since there's exactly one way to be at the starting position.

3. **Blocked Cells**: We will mark the blocked cells in our `dp` array such that if a cell is blocked, `dp[i][j]` will remain 0.

4. **Dynamic Programming Transition**: For each cell `(i, j)`, the number of ways to reach that cell can be computed as the sum of the ways to reach the cell directly above it `(i-1, j)` and the cell directly to the left of it `(i, j-1)`, provided those cells are within bounds and not blocked.

5. **Modulo Operation**: Since the number of paths can be large, we will take results modulo \(10^9 + 7\).

6. **Final Output**: The result will be found in `dp[h-1][w-1]` (the bottom-right corner of the grid).

Here is the complete Python program implementing the above logic:

```python
def count_paths(h, w, k, blocked_cells):
    MOD = 10**9 + 7
    
    # Create a 2D list initialized to 0
    dp = [[0] * w for _ in range(h)]
    
    # Mark blocked cells
    blocked = set()
    for r, c in blocked_cells:
        blocked.add((r - 1, c - 1))  # Convert to 0-indexed
    
    # Starting point
    dp[0][0] = 1
    
    # Fill the dp table
    for i in range(h):
        for j in range(w):
            if (i, j) in blocked:
                dp[i][j] = 0  # Blocked cell
            else:
                if i > 0:
                    dp[i][j] += dp[i - 1][j]  # From above
                if j > 0:
                    dp[i][j] += dp[i][j - 1]  # From left
                dp[i][j] %= MOD  # Take modulo
    
    return dp[h - 1][w - 1]  # Return the number of ways to reach (h, w)

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

# First line contains h, w, k
h, w, k = map(int, data[0].split())
blocked_cells = [tuple(map(int, line.split())) for line in data[1:k + 1]]

# Calculate the number of paths
result = count_paths(h, w, k, blocked_cells)

# Print the result
print(result)
```

### Explanation of the Code:
- We read the grid dimensions and the blocked cells from input.
- We initialize the `dp` array and mark the blocked cells.
- We iterate through each cell in the grid, updating the number of ways to reach each cell based on the cells above and to the left.
- Finally, we print the number of distinct paths to the bottom-right corner of the grid.