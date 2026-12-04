To solve the problem of counting the number of distinct paths in a grid while avoiding blocked cells, we can use dynamic programming. The idea is to create a 2D array `dp` where `dp[i][j]` represents the number of ways to reach cell `(i, j)` from the starting cell `(1, 1)`.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Start by initializing a 2D list `dp` with dimensions `(h+1) x (w+1)` (to accommodate 1-based indexing). Set `dp[1][1]` to 1 since there's exactly one way to be at the starting position.

2. **Blocked Cells**: Use a set to store the blocked cells for quick lookup.

3. **Dynamic Programming Transition**: Iterate through each cell in the grid. For each cell `(i, j)`, if it's not blocked, update `dp[i][j]` by adding the number of ways to reach it from the cell above `(i-1, j)` and the cell to the left `(i, j-1)`.

4. **Modulo Operation**: Since the number of paths can be large, take results modulo \(10^9 + 7\).

5. **Result**: The answer will be found in `dp[h][w]`, which gives the number of distinct paths to the bottom-right corner of the grid.

Here's the complete Python program implementing this logic:

```python
def count_paths(h, w, k, blocked_cells):
    MOD = 10**9 + 7
    
    # Create a set for blocked cells for quick lookup
    blocked = set((r, c) for r, c in blocked_cells)
    
    # Initialize the dp array
    dp = [[0] * (w + 1) for _ in range(h + 1)]
    
    # Starting point
    dp[1][1] = 1
    
    # Fill the dp array
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if (i, j) == (1, 1):  # Skip the starting cell
                continue
            if (i, j) in blocked:  # If the cell is blocked, skip it
                dp[i][j] = 0
            else:
                # Add paths from the top and left cells
                dp[i][j] = (dp[i - 1][j] + dp[i][j - 1]) % MOD
    
    # The answer is the number of ways to reach the bottom-right corner
    return dp[h][w]

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

h, w, k = map(int, data[0].split())
blocked_cells = [tuple(map(int, line.split())) for line in data[1:k + 1]]

# Calculate and print the result
result = count_paths(h, w, k, blocked_cells)
print(result)
```

### Explanation of the Code:
- We read the grid dimensions and the blocked cells from standard input.
- We initialize a dynamic programming table `dp` and set the starting position.
- We iterate through the grid, updating the number of paths to each cell based on the cells above and to the left, while checking for blocked cells.
- Finally, we print the number of paths to the bottom-right corner of the grid. 

This solution efficiently computes the number of paths while adhering to the constraints provided.