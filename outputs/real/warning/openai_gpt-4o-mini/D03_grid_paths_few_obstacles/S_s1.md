To solve the problem of counting the number of distinct paths a robot can take from the top-left corner to the bottom-right corner of a grid while avoiding certain cells (shelves), we can use dynamic programming. Here's a step-by-step breakdown of the approach:

1. **Grid Representation**: We will represent the warehouse floor as a 2D grid where each cell can either be free or blocked by a shelf.

2. **Dynamic Programming Table**: We will create a 2D list `dp` where `dp[i][j]` will store the number of ways to reach cell `(i, j)` from the starting cell `(1, 1)`.

3. **Base Case**: The starting position `dp[1][1]` is initialized to 1 since there's exactly one way to be at the starting position (by starting there).

4. **Transition**: For each cell `(i, j)`, the number of ways to reach it can be calculated as:
   - From the cell above it `(i-1, j)` if it exists and is not blocked.
   - From the cell to the left of it `(i, j-1)` if it exists and is not blocked.
   Thus, the formula becomes:
   ```
   dp[i][j] = dp[i-1][j] + dp[i][j-1] (if not blocked)
   ```

5. **Modulo Operation**: Since the number of paths can be large, we will take results modulo \(10^9 + 7\).

6. **Final Output**: The answer will be found in `dp[h][w]`, which represents the number of ways to reach the loading dock.

Here's the complete Python program implementing the above logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    MOD = 10**9 + 7
    
    # Read dimensions and number of shelves
    h, w, k = map(int, data[0].split())
    
    # Initialize the grid
    grid = [[0] * (w + 1) for _ in range(h + 1)]
    
    # Mark shelves in the grid
    for i in range(1, k + 1):
        r, c = map(int, data[i].split())
        grid[r][c] = -1  # Marking shelves with -1
    
    # Initialize the dp table
    dp = [[0] * (w + 1) for _ in range(h + 1)]
    dp[1][1] = 1  # Starting point
    
    # Fill the dp table
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if grid[i][j] == -1:  # If it's a shelf, skip
                dp[i][j] = 0
            else:
                if i > 1:
                    dp[i][j] += dp[i - 1][j]
                if j > 1:
                    dp[i][j] += dp[i][j - 1]
                dp[i][j] %= MOD  # Take modulo
    
    # The answer is the number of ways to reach the bottom-right corner
    print(dp[h][w])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and initialize the grid and the dynamic programming table.
- We mark the shelves in the grid.
- We iterate through each cell in the grid, updating the number of ways to reach each cell based on the cells above and to the left, while avoiding shelves.
- Finally, we print the number of distinct paths to the bottom-right corner of the grid.