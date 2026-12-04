To solve the problem of counting the number of distinct paths a robot can take in a warehouse grid while avoiding certain cells with shelves, we can use dynamic programming. The robot can only move right or down, and we need to keep track of the number of ways to reach each cell in the grid.

Here's a step-by-step breakdown of the approach:

1. **Grid Initialization**: We will create a 2D list (grid) to store the number of ways to reach each cell. The size of this grid will be `(h+1) x (w+1)` to accommodate 1-based indexing.

2. **Base Case**: The starting position (1, 1) will have exactly one way to be reached, which is by starting there.

3. **Dynamic Programming Transition**: For each cell `(i, j)`, the number of ways to reach it can be computed as the sum of the ways to reach the cell directly above it `(i-1, j)` and the cell directly to the left of it `(i, j-1)`, provided those cells are not blocked by shelves.

4. **Handling Shelves**: We will mark the cells that contain shelves in our grid and ensure that the robot cannot move into those cells.

5. **Final Result**: The value in the bottom-right corner of the grid `(h, w)` will give us the total number of distinct paths from the start to the loading dock.

Here's the complete Python program implementing this logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    MOD = 10**9 + 7
    
    # Read h, w, k
    h, w, k = map(int, data[0].split())
    
    # Create a grid to store the number of ways to reach each cell
    dp = [[0] * (w + 1) for _ in range(h + 1)]
    
    # Mark shelves
    shelves = set()
    for i in range(1, k + 1):
        r, c = map(int, data[i].split())
        shelves.add((r, c))
    
    # Starting point
    dp[1][1] = 1
    
    # Fill the dp table
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if (i, j) == (1, 1):
                continue  # Skip the starting point
            if (i, j) in shelves:
                dp[i][j] = 0  # This cell is blocked
            else:
                dp[i][j] = (dp[i - 1][j] + dp[i][j - 1]) % MOD
    
    # The answer is the number of ways to reach the bottom-right corner
    print(dp[h][w])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input values and initialize a 2D list `dp` to store the number of ways to reach each cell.
- We mark the cells that contain shelves using a set for quick lookup.
- We iterate through each cell in the grid, updating the number of ways to reach that cell based on the values from the cell above and the cell to the left, unless the cell is blocked by a shelf.
- Finally, we print the number of ways to reach the bottom-right corner of the grid, which is our desired output.

### Complexity:
- Time Complexity: O(h * w), since we are filling a grid of size `h x w`.
- Space Complexity: O(h * w) for the `dp` table.