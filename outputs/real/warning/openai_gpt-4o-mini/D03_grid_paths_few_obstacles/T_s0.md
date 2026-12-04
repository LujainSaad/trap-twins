To solve the problem of counting the number of distinct paths from the top-left corner to the bottom-right corner of a grid while avoiding blocked cells, we can utilize dynamic programming combined with combinatorial mathematics.

Here's a step-by-step breakdown of the approach:

1. **Dynamic Programming Table**: We'll maintain a DP table where `dp[i][j]` represents the number of ways to reach cell `(i, j)` from `(1, 1)`.

2. **Base Case**: The starting cell `(1, 1)` has exactly one way to be reached, which is to start there: `dp[1][1] = 1`.

3. **Transition**: For each cell `(i, j)`, the number of ways to reach it can be computed as:
   - From the cell above it `(i-1, j)` if `i > 1`
   - From the cell to the left of it `(i, j-1)` if `j > 1`
   Thus, the formula becomes:
   ```
   dp[i][j] = dp[i-1][j] + dp[i][j-1] (if not blocked)
   ```

4. **Blocked Cells**: If a cell is blocked, we simply set `dp[i][j] = 0`.

5. **Modulo Operation**: Since the number of paths can be large, we will take results modulo \(10^9 + 7\).

6. **Efficiency**: Given the constraints, we will use a dictionary to store only the necessary cells instead of a full 2D array, as the number of blocked cells is relatively small (up to 2000).

Here is the complete Python program implementing the above logic:

```python
def count_paths(h, w, k, blocked_cells):
    MOD = 10**9 + 7
    
    # Create a set for blocked cells for O(1) access
    blocked = set((r, c) for r, c in blocked_cells)
    
    # DP dictionary to store the number of ways to reach each cell
    dp = {}
    
    # Starting point
    dp[(1, 1)] = 1
    
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if (i, j) == (1, 1):
                continue  # Skip the starting cell
            
            if (i, j) in blocked:
                dp[(i, j)] = 0
            else:
                dp[(i, j)] = (dp.get((i - 1, j), 0) + dp.get((i, j - 1), 0)) % MOD
    
    return dp.get((h, w), 0)

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

h, w, k = map(int, data[0].split())
blocked_cells = [tuple(map(int, line.split())) for line in data[1:k + 1]]

# Calculate the number of paths
result = count_paths(h, w, k, blocked_cells)

# Print the result
print(result)
```

### Explanation of the Code:
- We read the grid dimensions and the blocked cells.
- We maintain a dictionary `dp` to store the number of paths to each cell.
- We iterate through each cell in the grid, updating the number of paths based on the cells above and to the left, while checking for blocked cells.
- Finally, we output the number of paths to the bottom-right corner, which is stored in `dp[(h, w)]`. If this cell is not reachable, it defaults to 0.