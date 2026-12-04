To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding blocked cells. The solution involves dynamic programming to efficiently compute the number of paths modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The grid has `h` rows and `w` columns, with `k` blocked cells. The movement is restricted to right or down directions. The starting and ending cells are guaranteed to be unblocked.
2. **Dynamic Programming Setup**: We use a 1D DP array where `dp[j]` represents the number of ways to reach the current row at column `j`. Initially, we set `dp[1] = 1` because there's exactly one way to be at the starting position (1, 1) before any moves.
3. **Processing Rows**: For each row from 1 to `h`, we compute a new DP array (`new_dp`). For each column `j` in the current row:
   - If the cell (i, j) is blocked, `new_dp[j]` is set to 0.
   - Otherwise, `new_dp[j]` is the sum of paths coming from the top (`dp[j]`) and paths coming from the left (`new_dp[j-1]`), modulo \(10^9 + 7\).
4. **Update DP Array**: After processing each row, update the DP array to `new_dp` for the next iteration.
5. **Result Extraction**: The value at `dp[w]` after processing all rows gives the number of paths from (1, 1) to (h, w), modulo \(10^9 + 7\).

### Solution Code
```python
mod = 10**9 + 7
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
    for _ in range(k):
        r = int(data[idx])
        c = int(data[idx + 1])
        idx += 2
        blocked.add((r, c))
    
    dp = [0] * (w + 1)
    dp[1] = 1
    
    for i in range(1, h + 1):
        new_dp = [0] * (w + 1)
        for j in range(1, w + 1):
            if (i, j) in blocked:
                new_dp[j] = 0
            else:
                top = dp[j]
                left = new_dp[j - 1]
                new_dp[j] = (top + left) % mod
        dp = new_dp
    
    print(dp[w] % mod)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The grid dimensions `h`, `w`, and the number of blocked cells `k` are read. The blocked cells are stored in a set for O(1) access checks.
2. **DP Array Setup**: The `dp` array is initialized with zeros, and `dp[1]` is set to 1 to represent the starting position.
3. **Row Processing**: For each row, a new DP array (`new_dp`) is created. For each cell in the row:
   - If the cell is blocked, the value is set to 0.
   - Otherwise, the value is computed as the sum of paths from the top (previous row's same column) and left (current row's previous column), modulo \(10^9 + 7\).
4. **Result**: After processing all rows, the value at `dp[w]` gives the number of valid paths from (1, 1) to (h, w), printed modulo \(10^9 + 7\).

This approach efficiently computes the number of paths using dynamic programming with O(h * w) time complexity and O(w) space complexity, making it suitable for the given constraints.