To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding blocked cells. The solution involves dynamic programming to efficiently compute the number of paths modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The grid has dimensions \(h \times w\) with \(k\) blocked cells. The movement is restricted to right or down directions. The starting and ending cells are guaranteed to be unblocked.
2. **Dynamic Programming Setup**: We use a dynamic programming approach where `dp_prev` and `dp_curr` arrays store the number of paths to each cell in the previous and current rows, respectively. This optimizes space usage to \(O(w)\).
3. **Initialization**: Initialize `dp_prev` such that `dp_prev[1] = 1` (representing the starting cell (1, 1)).
4. **Processing Rows**: For each row from 1 to \(h\):
   - Reset the current row's first element (column 0) to 0.
   - For each column from 1 to \(w\):
     - If the cell (i, j) is blocked, set `dp_curr[j] = 0`.
     - Otherwise, compute `dp_curr[j]` as the sum of paths from the cell above (`dp_prev[j]`) and the cell to the left (`dp_curr[j-1]`), modulo \(10^9 + 7\).
   - Swap `dp_prev` and `dp_curr` to reuse arrays for the next row.
5. **Result Extraction**: After processing all rows, the result is found in `dp_prev[w]`, representing the number of paths to (h, w).

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
        
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    blocked = set()
    idx = 3
    for i in range(k):
        r = int(data[idx])
        c = int(data[idx+1])
        idx += 2
        blocked.add((r, c))
        
    mod = 10**9 + 7
    
    dp_prev = [0] * (w + 1)
    dp_curr = [0] * (w + 1)
    
    dp_prev[1] = 1
    
    for i in range(1, h + 1):
        dp_curr[0] = 0
        for j in range(1, w + 1):
            if (i, j) in blocked:
                dp_curr[j] = 0
            else:
                dp_curr[j] = (dp_prev[j] + dp_curr[j - 1]) % mod
        dp_prev, dp_curr = dp_curr, dp_prev
        
    print(dp_prev[w] % mod)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first three values are grid dimensions \(h\), \(w\), and the number of blocked cells \(k\). The subsequent values are the coordinates of blocked cells.
2. **Blocked Cells Handling**: A set `blocked` is used to store the coordinates of blocked cells for O(1) access checks during path computation.
3. **Dynamic Programming Arrays**: Two arrays, `dp_prev` and `dp_curr`, are initialized to store paths for the previous and current rows, respectively. The starting cell (1, 1) is initialized to 1 in `dp_prev`.
4. **Row Processing**: For each row, the current row's first element (column 0) is reset to 0. For each subsequent column, if the cell is blocked, the path count is 0. Otherwise, it is the sum of paths from the cell above (from `dp_prev`) and the cell to the left (from `dp_curr`), modulo \(10^9 + 7\).
5. **Array Swapping**: After processing each row, `dp_prev` and `dp_curr` are swapped to reuse arrays for the next row, optimizing space.
6. **Output**: The result is the value at `dp_prev[w]`, representing the number of paths to the bottom-right corner, modulo \(10^9 + 7\).

This approach efficiently computes the number of paths while handling blocked cells and optimizing space usage through dynamic programming and array swapping.