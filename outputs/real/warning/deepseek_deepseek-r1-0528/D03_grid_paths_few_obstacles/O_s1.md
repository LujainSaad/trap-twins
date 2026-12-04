To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding certain blocked cells. The solution involves dynamic programming to efficiently compute the number of valid paths modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The grid has dimensions \(h \times w\) with \(k\) blocked cells. The movement is restricted to right or down directions. The start and end cells are guaranteed to be unblocked.
2. **Dynamic Programming Setup**: We use a 2D DP array where `dp[i][j]` represents the number of paths to reach cell \((i, j)\) from the start cell \((0, 0)\) (converted to 0-indexed for easier array manipulation).
3. **Initialization**: The start cell \((0, 0)\) is initialized to 1 if it's unblocked (which it always is, per the problem statement).
4. **Filling the DP Array**: For each cell \((i, j)\):
   - If the cell is blocked, `dp[i][j]` is set to 0.
   - Otherwise, the value is derived from the sum of paths coming from the top cell \((i-1, j)\) and the left cell \((i, j-1)\), modulo \(10^9 + 7\).
5. **Result Extraction**: The result is found in `dp[h-1][w-1]`, which holds the number of valid paths to the end cell.

### Solution Code
```python
MOD = 10**9 + 7

def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    block_set = set()
    index = 3
    for _ in range(k):
        r = int(data[index])
        c = int(data[index + 1])
        index += 2
        block_set.add((r - 1, c - 1))
    
    dp = [[0] * w for _ in range(h)]
    
    if (0, 0) in block_set:
        dp[0][0] = 0
    else:
        dp[0][0] = 1
    
    for i in range(h):
        for j in range(w):
            if i == 0 and j == 0:
                continue
            if (i, j) in block_set:
                dp[i][j] = 0
            else:
                top = dp[i - 1][j] if i - 1 >= 0 else 0
                left = dp[i][j - 1] if j - 1 >= 0 else 0
                dp[i][j] = (top + left) % MOD
    
    print(dp[h - 1][w - 1] % MOD)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first three values are grid dimensions \(h\), \(w\), and the number of blocked cells \(k\).
2. **Blocked Cells Handling**: The blocked cells are stored in a set for O(1) access checks during DP computation.
3. **DP Array Initialization**: The DP array is initialized with zeros. The start cell \((0, 0)\) is set to 1 since it's the starting point.
4. **DP Array Population**: For each cell \((i, j)\):
   - If the cell is blocked, it's marked as 0.
   - Otherwise, the value is computed as the sum of paths from the top and left cells, ensuring results are modulo \(10^9 + 7\).
5. **Output**: The value at `dp[h-1][w-1]` gives the number of valid paths from start to end, printed modulo \(10^9 + 7\).

This approach efficiently computes the solution using dynamic programming, leveraging the constraints to ensure optimal performance. The use of a set for blocked cells ensures quick lookups, and the DP array efficiently accumulates path counts while respecting movement constraints.