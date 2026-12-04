To solve this problem, we need to count the number of distinct paths a robot can take from the start cell (1, 1) to the destination cell (h, w) in a grid with obstacles. The robot can only move right or down, and certain cells contain shelves that the robot cannot enter. The solution involves dynamic programming to efficiently compute the number of paths while avoiding obstacles.

### Approach
1. **Problem Analysis**: The robot starts at (1, 1) and must reach (h, w) by moving only right or down. The grid has obstacles (shelves) that the robot cannot pass through. The solution requires counting all possible paths modulo \(10^9 + 7\).

2. **Dynamic Programming (DP) Setup**: We use a DP approach where `dp[i][j]` represents the number of paths to reach cell (i, j). The robot can reach (i, j) either from (i-1, j) (above) or (i, j-1) (left), provided those cells are not obstacles.

3. **Handling Obstacles**: We store obstacle positions in a set for O(1) lookups. If a cell (i, j) is an obstacle, `dp[i][j]` is set to 0.

4. **Initialization**: The start cell (1, 1) is initialized to 1. For the first row, each cell can only be reached from the left. Similarly, for the first column, each cell can only be reached from above.

5. **Efficiency Optimization**: To optimize space, we use two 1D arrays (`dp0` for the previous row and `dp1` for the current row) instead of a full 2D grid. This reduces the space complexity to O(w).

6. **Modulo Handling**: Since the number of paths can be very large, all additions are performed modulo \(10^9 + 7\) to prevent overflow and meet the problem requirements.

### Solution Code
```python
mod_val = 10**9 + 7

def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    obstacles = set()
    index = 3
    for i in range(k):
        r = int(data[index])
        c = int(data[index + 1])
        index += 2
        obstacles.add((r, c))
    
    if k > 0 and (h, w) in obstacles:
        print(0)
        return
        
    dp0 = [0] * (w + 1)
    dp1 = [0] * (w + 1)
    
    for j in range(1, w + 1):
        if (1, j) in obstacles:
            dp1[j] = 0
        else:
            if j == 1:
                dp1[j] = 1
            else:
                dp1[j] = dp1[j - 1]
    
    if h == 1:
        print(dp1[w] % mod_val)
        return
        
    for i in range(2, h + 1):
        dp0, dp1 = dp1, dp0
        for j in range(1, w + 1):
            if (i, j) in obstacles:
                dp1[j] = 0
            else:
                if j == 1:
                    dp1[j] = dp0[j]
                else:
                    dp1[j] = (dp0[j] + dp1[j - 1]) % mod_val
                    
    print(dp1[w] % mod_val)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first three values are grid dimensions (h, w) and the number of obstacles (k). The subsequent lines define the obstacle positions.
2. **Obstacle Check**: The destination cell (h, w) is checked for obstacles; if obstructed, the output is 0 immediately.
3. **DP Initialization**: Two arrays `dp0` (previous row) and `dp1` (current row) are initialized to store path counts. The first row is processed separately since paths can only come from the left.
4. **Processing Rows**: For each subsequent row, the robot can reach a cell from above (previous row) or left (current row). Path counts are updated accordingly, with modulo operations to handle large numbers.
5. **Output**: The value at `dp1[w]` gives the number of paths to (h, w), printed modulo \(10^9 + 7\).

This approach efficiently computes the path count using dynamic programming with optimized space, handling obstacles and large numbers appropriately.