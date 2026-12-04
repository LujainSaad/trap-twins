Here's a complete Python program that solves the problem of counting the number of different routes a robot can take in a warehouse grid while avoiding shelves. The program uses dynamic programming to calculate the number of ways to reach each cell in the grid, taking into account the obstacles (shelves).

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

1. **Input Reading**: The program reads all input at once and splits it into lines. The first line contains the dimensions of the grid and the number of shelves. The subsequent lines contain the coordinates of the shelves.

2. **Shelf Storage**: A set is used to store the coordinates of the shelves for quick lookup.

3. **Dynamic Programming Table**: A 2D list `dp` is created to store the number of ways to reach each cell. The dimensions of the list are `(h + 1) x (w + 1)` to accommodate 1-based indexing.

4. **Base Case**: The starting cell `(1, 1)` is initialized to `1` since there is one way to be at the start (by starting there).

5. **Filling the DP Table**: The program iterates through each cell in the grid. If the cell is a shelf, it is set to `0`. Otherwise, the number of ways to reach the cell is the sum of the ways to reach the cell directly above it and the cell directly to the left of it.

6. **Output**: Finally, the number of ways to reach the bottom-right corner `(h, w)` is printed, modulo \(10^9 + 7\).

### Complexity:
- **Time Complexity**: \(O(h \times w)\), which is efficient given the constraints.
- **Space Complexity**: \(O(h \times w)\) for the DP table.