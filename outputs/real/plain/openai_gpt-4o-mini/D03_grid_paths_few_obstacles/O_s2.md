Here's a complete Python program that solves the "Blocked Grid" problem as described. The program uses dynamic programming to count the number of paths from the top-left corner to the bottom-right corner of the grid while avoiding blocked cells.

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    MOD = 10**9 + 7
    
    # Read h, w, k
    h, w, k = map(int, data[0].split())
    
    # Initialize the grid and blocked cells
    blocked = set()
    for i in range(1, k + 1):
        r, c = map(int, data[i].split())
        blocked.add((r, c))
    
    # Create a DP table
    dp = [[0] * (w + 1) for _ in range(h + 1)]
    
    # Starting point
    dp[1][1] = 1
    
    # Fill the DP table
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if (i, j) == (1, 1):
                continue  # Skip the starting point
            if (i, j) in blocked:
                dp[i][j] = 0  # Blocked cell
            else:
                dp[i][j] = (dp[i - 1][j] + dp[i][j - 1]) % MOD
    
    # The answer is the number of ways to reach (h, w)
    print(dp[h][w])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the dimensions of the grid and the number of blocked cells. The subsequent lines contain the coordinates of the blocked cells.

2. **Blocked Cells Storage**: A set is used to store the blocked cells for O(1) average time complexity when checking if a cell is blocked.

3. **Dynamic Programming Table Initialization**: A 2D list `dp` is created to store the number of ways to reach each cell. The dimensions of this list are `(h + 1) x (w + 1)` to accommodate 1-based indexing.

4. **Base Case**: The starting cell `(1, 1)` is initialized to 1 since there is one way to be at the start.

5. **Filling the DP Table**: The program iterates through each cell in the grid. For each cell that is not blocked, it calculates the number of ways to reach that cell by summing the ways to reach the cell directly above it and the cell directly to the left.

6. **Output**: Finally, the program prints the number of ways to reach the bottom-right corner of the grid `(h, w)`.

### Complexity:
- **Time Complexity**: O(h * w), where h is the number of rows and w is the number of columns.
- **Space Complexity**: O(h * w) for the DP table. 

This solution efficiently handles the constraints provided in the problem statement.