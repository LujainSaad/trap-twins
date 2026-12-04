To solve this problem, we need to determine the number of distinct paths a robot can take from the start cell (1, 1) to the destination cell (h, w) on a grid with obstacles (shelves). The robot can only move right or down, and it cannot enter any cell that contains an obstacle. The solution involves dynamic programming to efficiently count the paths while avoiding obstacles.

### Approach
1. **Problem Analysis**: The robot starts at (1, 1) and must reach (h, w) by moving only right or down. The grid has obstacles that the robot cannot pass through. The solution requires counting all valid paths modulo \(10^9 + 7\).

2. **Dynamic Programming (DP) Setup**: We use a DP table `dp` where `dp[i][j]` represents the number of paths to reach cell (i, j). The table is initialized with zeros, except for the start cell (1, 1), which is set to 1.

3. **Obstacle Handling**: We maintain a set of obstacle coordinates. For each cell (i, j), if it is an obstacle, `dp[i][j]` remains 0. Otherwise, the value is computed as the sum of paths from the top cell (i-1, j) and the left cell (i, j-1).

4. **Modulo Operation**: Since the number of paths can be very large, all operations are performed modulo \(10^9 + 7\) to prevent integer overflow and meet the problem requirements.

5. **Edge Cases**: The start and destination cells are guaranteed to be free of obstacles. We skip any obstacle coordinates that match these cells during input processing.

### Solution Code
```python
mod_val = 10**9 + 7

import sys

def main():
    data = sys.stdin.readline().split()
    if not data:
        print(0)
        return
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    
    obstacles = set()
    for _ in range(k):
        data_line = sys.stdin.readline().split()
        if not data_line:
            continue
        r = int(data_line[0])
        c = int(data_line[1])
        if (r, c) == (1, 1) or (r, c) == (h, w):
            continue
        obstacles.add((r, c))
    
    dp = [[0] * (w + 1) for _ in range(h + 1)]
    dp[1][1] = 1
    
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if i == 1 and j == 1:
                continue
            if (i, j) in obstacles:
                dp[i][j] = 0
            else:
                dp[i][j] = (dp[i - 1][j] + dp[i][j - 1]) % mod_val
    
    print(dp[h][w] % mod_val)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The code reads the grid dimensions (h, w) and the number of obstacles (k). It then reads each obstacle's coordinates, skipping those that match the start or destination cells.
2. **DP Table Setup**: A 2D list `dp` is initialized with zeros. The start cell (1, 1) is set to 1 because there's exactly one way to be at the starting position.
3. **Filling DP Table**: For each cell (i, j), if it's an obstacle, the value remains 0. Otherwise, the value is the sum of paths from the cell above (i-1, j) and the cell to the left (i, j-1), modulo \(10^9 + 7\).
4. **Result Extraction**: The value at `dp[h][w]` gives the number of valid paths from (1, 1) to (h, w), printed modulo \(10^9 + 7\).

This approach efficiently computes the number of paths using dynamic programming while handling obstacles and large numbers with modulo operations. The complexity is O(h * w), which is optimal for the given constraints.