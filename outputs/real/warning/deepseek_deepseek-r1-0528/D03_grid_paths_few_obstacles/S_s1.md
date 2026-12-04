To solve this problem, we need to count the number of paths a robot can take from the start cell (1, 1) to the end cell (h, w) in a grid, moving only right or down, while avoiding certain obstacle cells. The solution involves dynamic programming to efficiently compute the number of paths while considering the constraints.

### Approach
1. **Problem Analysis**: The robot starts at (1, 1) and must reach (h, w) by moving only right or down. Some cells are blocked by shelves (obstacles), which the robot cannot enter. The solution requires counting all valid paths modulo \(10^9 + 7\).

2. **Dynamic Programming (DP) Setup**: We use a 1D DP array to optimize space. The array `dp_prev` keeps track of the number of paths to each cell in the previous row. For the current row, we compute the number of paths based on the previous row and the current row's left cell.

3. **Handling Obstacles**: Before processing each cell, we check if it is an obstacle. If it is, the number of paths to that cell is zero. Otherwise, we compute the paths by summing paths from the cell above (from `dp_prev`) and the cell to the left (from the current row).

4. **Initialization**: The start cell (1, 1) is initialized to 1 if it's not an obstacle. The first row is processed separately since movement is only possible from the left. Subsequent rows are processed by considering paths from above and left.

5. **Modulo Operation**: Since the result can be very large, all operations are performed modulo \(10^9 + 7\) to prevent integer overflow and meet the problem requirements.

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
    obstacles = set()
    idx = 3
    for i in range(k):
        r = int(data[idx])
        c = int(data[idx + 1])
        idx += 2
        obstacles.add((r, c))
    
    dp_prev = [0] * (w + 1)
    if (1, 1) in obstacles:
        dp_prev[1] = 0
    else:
        dp_prev[1] = 1
    
    for j in range(2, w + 1):
        if (1, j) in obstacles:
            dp_prev[j] = 0
        else:
            dp_prev[j] = dp_prev[j - 1]
    
    for i in range(2, h + 1):
        curr = [0] * (w + 1)
        if (i, 1) in obstacles:
            curr[1] = 0
        else:
            curr[1] = dp_prev[1]
        curr[1] %= mod
        
        for j in range(2, w + 1):
            if (i, j) in obstacles:
                curr[j] = 0
            else:
                curr[j] = (dp_prev[j] + curr[j - 1]) % mod
        dp_prev = curr
    
    print(dp_prev[w] % mod)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first three values are grid dimensions `h`, `w`, and the number of obstacles `k`. The obstacles are stored in a set for O(1) access checks.
2. **Initialization**: The DP array `dp_prev` is initialized for the first row. The start cell (1, 1) is set to 1 if it's not an obstacle.
3. **First Row Processing**: For each subsequent cell in the first row, if the cell is not an obstacle, the number of paths is the same as the cell to its left (since movement is only possible from the left in the first row).
4. **Subsequent Rows Processing**: For each row from 2 to `h`, the current row's path counts are computed. The first cell of the row (column 1) can only be reached from the cell above. For other cells, the number of paths is the sum of paths from the cell above and the cell to the left, modulo \(10^9 + 7\).
5. **Output**: After processing all rows, the value at `dp_prev[w]` gives the number of paths to the end cell (h, w), printed modulo \(10^9 + 7\).

This approach efficiently computes the number of paths using dynamic programming with optimized space, handling obstacles by skipping blocked cells during computation. The modulo operation ensures the solution fits within standard integer limits.