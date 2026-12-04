To solve the problem of counting the number of distinct routes a robot can take from the top-left corner to the bottom-right corner of a grid while avoiding certain cells (shelves), we can use dynamic programming. The approach involves creating a 2D array to store the number of ways to reach each cell in the grid.

Here's a step-by-step breakdown of the solution:

1. **Grid Initialization**: We create a 2D list `dp` where `dp[i][j]` represents the number of ways to reach cell `(i, j)`.

2. **Base Case**: The starting position `(1, 1)` (which corresponds to `dp[0][0]` in 0-indexed Python) is initialized to 1 since there is one way to be at the starting point (by starting there).

3. **Dynamic Programming Transition**:
   - For each cell `(i, j)`, if it is not a shelf, the number of ways to reach it can be computed as the sum of the ways to reach the cell directly above it `(i-1, j)` and the cell directly to the left `(i, j-1)`.
   - If the cell is a shelf, we set `dp[i][j]` to 0.

4. **Modulo Operation**: Since the number of ways can be large, we take results modulo \(10^9 + 7\).

5. **Final Result**: The answer will be found in `dp[h-1][w-1]`, which gives the number of ways to reach the bottom-right corner.

Here is the complete Python program implementing this approach:

```python
def count_routes(h, w, k, shelves):
    MOD = 10**9 + 7
    
    # Create a grid to mark shelves
    grid = [[0] * w for _ in range(h)]
    for r, c in shelves:
        grid[r-1][c-1] = 1  # Mark shelves in 0-indexed grid
    
    # Create a dp array
    dp = [[0] * w for _ in range(h)]
    
    # Starting point
    dp[0][0] = 1  # There's one way to be at the start
    
    # Fill the dp array
    for i in range(h):
        for j in range(w):
            if grid[i][j] == 1:  # If it's a shelf, skip
                dp[i][j] = 0
            else:
                if i > 0:
                    dp[i][j] += dp[i-1][j]  # From above
                if j > 0:
                    dp[i][j] += dp[i][j-1]  # From left
                dp[i][j] %= MOD  # Take modulo
    
    # The answer is the number of ways to reach the bottom-right corner
    return dp[h-1][w-1]

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

h, w, k = map(int, data[0].split())
shelves = [tuple(map(int, line.split())) for line in data[1:k+1]]

# Calculate the number of routes
result = count_routes(h, w, k, shelves)

# Print the result
print(result)
```

### Explanation of the Code:
- We read the dimensions of the grid and the shelf positions.
- We initialize a grid to mark the positions of shelves.
- We then use a nested loop to fill the `dp` array based on the rules described.
- Finally, we print the number of distinct routes modulo \(10^9 + 7\). 

This solution efficiently computes the result in \(O(h \times w)\) time, which is feasible given the constraints.