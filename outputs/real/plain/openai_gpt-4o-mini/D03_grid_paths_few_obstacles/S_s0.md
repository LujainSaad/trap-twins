Here is a complete Python 3 program that solves the problem of counting the number of different routes a robot can take in a warehouse grid, avoiding shelves:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    MOD = 10**9 + 7
    
    # Read h, w, k
    h, w, k = map(int, data[0].split())
    
    # Create a grid to mark shelves
    shelves = set()
    for i in range(1, k + 1):
        r, c = map(int, data[i].split())
        shelves.add((r, c))
    
    # Create a DP table
    dp = [[0] * (w + 1) for _ in range(h + 1)]
    
    # Starting point
    dp[1][1] = 1
    
    # Fill the DP table
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if (i, j) == (1, 1):
                continue  # Skip the starting point
            if (i, j) in shelves:
                dp[i][j] = 0  # This cell is blocked by a shelf
            else:
                dp[i][j] = (dp[i - 1][j] + dp[i][j - 1]) % MOD
    
    # The answer is the number of ways to reach the bottom-right corner
    print(dp[h][w])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid and the number of shelves. The subsequent lines contain the coordinates of the shelves.

2. **Grid Initialization**: A set called `shelves` is created to store the coordinates of the cells that contain shelves.

3. **Dynamic Programming Table**: A 2D list `dp` is initialized to store the number of ways to reach each cell in the grid. The size of the list is `(h + 1) x (w + 1)` to accommodate 1-based indexing.

4. **Base Case**: The starting position `(1, 1)` is initialized to `1`, indicating that there is one way to be at the starting point.

5. **Filling the DP Table**: The program iterates through each cell in the grid:
   - If the cell is the starting point, it is skipped.
   - If the cell is a shelf, it is set to `0` (no ways to reach it).
   - Otherwise, the number of ways to reach the current cell is the sum of the ways to reach the cell directly above it and the cell directly to the left of it, taken modulo `10^9 + 7`.

6. **Output**: Finally, the program prints the number of ways to reach the loading dock at `(h, w)`.

### Complexity:
- **Time Complexity**: O(h * w), as we fill each cell in the grid once.
- **Space Complexity**: O(h * w) for the DP table.