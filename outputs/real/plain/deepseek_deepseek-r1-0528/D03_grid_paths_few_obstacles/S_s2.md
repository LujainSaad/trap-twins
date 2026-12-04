
To solve this problem, we need to count the number of paths a robot can take from the start cell (1, 1) to the destination cell (h, w) in a grid, moving only right or down, while avoiding obstacles (shelves). The solution involves dynamic programming to efficiently compute the number of paths modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The robot starts at the top-left corner (1, 1) and must reach the bottom-right corner (h, w). It can only move right or down. Some cells contain shelves (obstacles) that the robot cannot pass through. The solution requires counting all possible paths from the start to the destination without passing through any obstacles.

2. **Dynamic Programming (DP) Setup**: We use a DP array where `dp[j]` represents the number of ways to reach the cell in the current row at column `j`. The solution processes the grid row by row, updating the DP array based on the previous row's values and the current row's obstacles.

3. **Initialization**: 
   - The start cell (0, 0) in 0-based indexing is initialized to 1.
   - The first row is filled by moving right from the start. If an obstacle is encountered, subsequent cells in the row are set to 0 since the robot cannot move past the obstacle.

4. **Processing Subsequent Rows**:
   - For each subsequent row, the first column is initialized based on the value from the previous row's first column (if not blocked by an obstacle).
   - For each subsequent column in the row, the value is computed as the sum of paths from the cell above (previous row) and the cell to the left (current row), modulo \(10^9 + 7\). If an obstacle is present, the cell's value is set to 0.

5. **Result Extraction**: The value at `dp[w-1]` (0-based index for the destination) gives the number of paths modulo \(10^9 + 7\).

### Solution Code
```python
import sys

mod = 10**9 + 7

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    obstacles = set()
    idx = 3
    for i in range(k):
        r = int(data[idx])
        c = int(data[idx + 1])
        idx += 2
        obstacles.add((r - 1, c - 1))
    
    dp = [0] * w
    if (0, 0) in obstacles:
        dp[0] = 0
    else:
        dp[0] = 1
    
    for j in range(1, w):
        if (0, j) in obstacles:
            dp[j] = 0
        else:
            dp[j] = dp[j - 1]
    
    for i in range(1, h):
        new_dp = [0] * w
        if (i, 0) in obstacles:
            new_dp[0] = 0
        else:
            new_dp[0] = dp[0] % mod
        
        for j in range(1, w):
            if (i, j) in obstacles:
                new_dp[j] = 0
            else:
                new_dp[j] = (dp[j] + new_dp[j - 1]) % mod
        
        dp = new_dp
    
    print(dp[w - 1] % mod)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first three values are grid dimensions `h`, `w`, and the number of obstacles `k`. The subsequent lines define the obstacle positions, stored in a set for O(1) access checks.
2. **Initialization**: The DP array `dp` is initialized for the first row. The start cell (0, 0) is set to 1 if not blocked by an obstacle. The rest of the first row is filled by moving right, setting values to 0 if an obstacle is encountered.
3. **Processing Rows**: For each subsequent row:
   - The first column is set based on the previous row's first column value (mod \(10^9 + 7\)) if not blocked.
   - Subsequent columns are computed as the sum of paths from the cell above (from `dp[j]`) and the cell to the left (from `new_dp[j-1]`), again modulo \(10^9 + 7\). Obstacles set the current cell's value to 0.
4. **Result**: The value at `dp[w-1]` (the destination) is printed modulo \(10^9 + 7\).

This approach efficiently computes the number of paths using dynamic programming with O(h*w) time complexity and O(w) space complexity, suitable for the given constraints.