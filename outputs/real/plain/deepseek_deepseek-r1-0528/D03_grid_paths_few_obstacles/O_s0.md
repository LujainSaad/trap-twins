To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding blocked cells. The solution involves dynamic programming to efficiently compute the number of paths modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The grid has `h` rows and `w` columns, with `k` blocked cells. The movement is restricted to right or down directions. The starting and ending cells are guaranteed not to be blocked.
2. **Dynamic Programming Setup**: We use a dynamic programming (DP) approach where `dp_prev[j]` represents the number of paths to reach the cell in the current row and column `j` from the previous row. For the first row, we initialize the DP array by setting `dp_prev[1] = 1` (the starting cell) and then propagate the values to the right, considering blocked cells.
3. **Handling Subsequent Rows**: For each subsequent row (from 2 to `h`), we:
   - Initialize the first column of the current row (`dp_curr[1]`) based on whether the cell is blocked. If not blocked, it inherits the value from the cell directly above (`dp_prev[1]`).
   - For each subsequent column (from 2 to `w`), if the cell is not blocked, compute the number of paths as the sum of paths from the cell above (`dp_prev[j]`) and the cell to the left (`dp_curr[j-1]`), modulo \(10^9 + 7\).
4. **Result Extraction**: After processing all rows, the result is found in `dp_prev[w]`, which we output modulo \(10^9 + 7\).

### Solution Code
```python
mod = 10**9 + 7

def main():
    import sys
    data = sys.stdin.readline().split()
    if not data:
        print(0)
        return
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    blocked = set()
    for _ in range(k):
        data_line = sys.stdin.readline().split()
        if data_line:
            r = int(data_line[0])
            c = int(data_line[1])
            blocked.add((r, c))
    
    dp_prev = [0] * (w + 1)
    if (1, 1) in blocked:
        dp_prev[1] = 0
    else:
        dp_prev[1] = 1
        
    for j in range(2, w + 1):
        if (1, j) in blocked:
            dp_prev[j] = 0
        else:
            dp_prev[j] = dp_prev[j - 1]
            
    if h == 1:
        print(dp_prev[w] % mod)
        return
        
    for i in range(2, h + 1):
        dp_curr = [0] * (w + 1)
        if (i, 1) in blocked:
            dp_curr[1] = 0
        else:
            dp_curr[1] = dp_prev[1]
            
        for j in range(2, w + 1):
            if (i, j) in blocked:
                dp_curr[j] = 0
            else:
                total = dp_prev[j] + dp_curr[j - 1]
                dp_curr[j] = total % mod
                
        dp_prev = dp_curr
        
    print(dp_prev[w] % mod)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The code starts by reading the grid dimensions (`h`, `w`) and the number of blocked cells (`k`). The blocked cells are stored in a set for quick lookup.
2. **First Row Processing**: The DP array `dp_prev` is initialized for the first row. The starting cell (1, 1) is set to 1 if not blocked. The rest of the cells in the first row are processed to carry over the value from the left if not blocked.
3. **Single Row Check**: If the grid has only one row, the result is directly taken from `dp_prev[w]` modulo \(10^9 + 7\).
4. **Subsequent Rows Processing**: For each subsequent row, the first column is initialized based on the cell above. For each subsequent column, the number of paths is computed as the sum of paths from the cell above and the cell to the left, modulo \(10^9 + 7\).
5. **Result Output**: After processing all rows, the result is found in `dp_prev[w]`, which is printed modulo \(10^9 + 7\).

This approach efficiently computes the number of paths using dynamic programming with optimized space complexity, leveraging modulo operations to handle large numbers. The solution efficiently checks for blocked cells and propagates path counts row by row.