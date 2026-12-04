To solve this problem, we need to count the number of paths a robot can take from the start cell (1, 1) to the end cell (h, w) in a grid with obstacles. The robot can only move right or down, and it cannot enter any cell that contains a shelf (obstacle). The solution involves dynamic programming to efficiently compute the number of paths while considering the obstacles.

### Approach
1. **Problem Analysis**: The robot starts at the top-left corner (1, 1) and must reach the bottom-right corner (h, w). The grid has dimensions h rows and w columns, with k obstacles (shelves). The robot can only move right or down, so any path from start to end will consist of exactly (h + w - 2) moves: (h-1) down and (w-1) right moves.

2. **Dynamic Programming (DP) Setup**: We use a DP approach where `dp[i][j]` represents the number of paths to reach cell (i, j) from the start cell. The solution leverages the fact that the number of paths to any cell (i, j) is the sum of paths from the cell above (i-1, j) and the cell to the left (i, j-1), provided those cells are accessible.

3. **Handling Obstacles**: Cells containing obstacles are marked, and the DP value for these cells is set to 0 since no paths can pass through them. The start and end cells are guaranteed to be free of obstacles.

4. **Efficiency Optimization**: To optimize space, we use a 1D array that stores the current row's DP values, updating it iteratively from the top row to the bottom row. This reduces the space complexity from O(h*w) to O(w).

5. **Modulo Operation**: Since the result can be very large, all operations are performed modulo \(10^9 + 7\) to keep numbers manageable.

### Solution Code
```python
MOD = 10**9 + 7

def main():
    import sys
    input = sys.stdin.read().split()
    if not input:
        print(0)
        return
    
    h = int(input[0])
    w = int(input[1])
    k = int(input[2])
    obstacles_set = set()
    index = 3
    for _ in range(k):
        r = int(input[index])
        c = int(input[index + 1])
        index += 2
        pt = (r - 1, c - 1)
        if pt == (0, 0) or pt == (h - 1, w - 1):
            continue
        obstacles_set.add(pt)
    
    if h <= 0 or w <= 0:
        print(0)
        return
    
    dp_prev = [0] * w
    if (0, 0) in obstacles_set:
        dp_prev[0] = 0
    else:
        dp_prev[0] = 1
    
    for j in range(1, w):
        if (0, j) in obstacles_set:
            dp_prev[j] = 0
        else:
            dp_prev[j] = dp_prev[j - 1]
    
    if h == 1:
        print(dp_prev[w - 1] % MOD)
        return
    
    for i in range(1, h):
        dp_curr = [0] * w
        if (i, 0) in obstacles_set:
            dp_curr[0] = 0
        else:
            dp_curr[0] = dp_prev[0]
        
        for j in range(1, w):
            if (i, j) in obstacles_set:
                dp_curr[j] = 0
            else:
                dp_curr[j] = (dp_prev[j] + dp_curr[j - 1]) % MOD
        
        dp_prev = dp_curr
    
    print(dp_prev[w - 1] % MOD)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first three values are grid dimensions (h, w) and the number of obstacles (k). Subsequent lines provide obstacle coordinates.
2. **Obstacle Handling**: Obstacles are stored in a set for O(1) access checks. The start (0, 0) and end (h-1, w-1) cells are explicitly excluded from the obstacle set as per problem constraints.
3. **DP Initialization**: The first row of the DP array (`dp_prev`) is initialized. The first cell is set to 1 (the start), and subsequent cells in the first row are set to 1 if accessible (no obstacles), otherwise 0.
4. **Processing Rows**: For each subsequent row, the DP array for the current row (`dp_curr`) is computed. The first cell of each row is set based on the cell above it. For other cells, the value is derived from the sum of paths from the top and left cells, modulo \(10^9 + 7\).
5. **Result Extraction**: After processing all rows, the value at `dp_prev[w - 1]` gives the number of paths to the end cell, which is printed modulo \(10^9 + 7\).

This approach efficiently computes the number of paths while handling obstacles and large numbers through modulo operations, ensuring optimal performance and correctness.