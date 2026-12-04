To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding certain blocked cells. The solution involves dynamic programming combined with combinatorial mathematics to efficiently compute the number of paths modulo \(10^9 + 7\).

### Approach
1. **Precompute Factorials and Inverse Factorials**: Since the grid dimensions can be as large as \(10^5\), we precompute factorials and their modular inverses up to \(2 \times 10^5\) (the maximum possible sum of grid dimensions) using Fermat's Little Theorem for efficient computation of binomial coefficients.
2. **Combinatorial Path Counting**: The number of paths from (1, 1) to any cell (r, c) is given by the binomial coefficient \(C((r-1) + (c-1), (r-1))\), which represents the number of ways to arrange the right and down moves.
3. **Dynamic Programming with Obstacles**: We process all points (including start, end, and blocked cells) in sorted order (by row then column). For each point, we compute the number of valid paths by subtracting paths that pass through any preceding blocked cells. This involves:
   - **Initialization**: For each point, initialize the path count as the total paths from (1, 1) to that point without considering obstacles.
   - **Subtraction of Invalid Paths**: For each obstacle encountered before the current point, subtract the number of paths that pass through that obstacle multiplied by the paths from the obstacle to the current point.
4. **Modulo Handling**: Ensure all operations are performed modulo \(10^9 + 7\), adjusting for negative values by adding the modulus if necessary.

### Solution Code
```python
import sys

MOD = 10**9 + 7
maxN = 200000

fact = [1] * (maxN + 1)
inv_fact = [1] * (maxN + 1)

for i in range(1, maxN + 1):
    fact[i] = fact[i - 1] * i % MOD

inv_fact[maxN] = pow(fact[maxN], MOD - 2, MOD)
for i in range(maxN, 0, -1):
    inv_fact[i - 1] = inv_fact[i] * i % MOD

def nCr(n, r):
    if r < 0 or r > n:
        return 0
    return fact[n] * inv_fact[r] % MOD * inv_fact[n - r] % MOD

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    obstacles = []
    idx = 3
    for i in range(k):
        r = int(data[idx])
        c = int(data[idx + 1])
        idx += 2
        obstacles.append((r, c))
    
    points = [(1, 1)]
    points.extend(obstacles)
    points.append((h, w))
    points.sort(key=lambda x: (x[0], x[1]))
    
    n = len(points)
    is_obs = [False] * n
    for i in range(1, n - 1):
        is_obs[i] = True
        
    dp = [0] * n
    
    for i in range(n):
        r, c = points[i]
        total_moves = r + c - 2
        down_moves = r - 1
        dp[i] = nCr(total_moves, down_moves)
        
        total_sub = 0
        for j in range(i):
            if not is_obs[j]:
                continue
            rj, cj = points[j]
            dr = r - rj
            dc = c - cj
            if dr < 0 or dc < 0:
                continue
            moves = dr + dc
            ways = nCr(moves, dr)
            total_sub = (total_sub + dp[j] * ways) % MOD
        
        dp[i] = (dp[i] - total_sub) % MOD
        if dp[i] < 0:
            dp[i] += MOD
            
    print(dp[n - 1] % MOD)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Precomputation**: Factorials and their modular inverses up to \(200,000\) are precomputed to efficiently calculate binomial coefficients \(C(n, k)\) modulo \(10^9 + 7\).
2. **Input Handling**: The grid dimensions (h, w) and the number of blocked cells (k) are read, followed by the coordinates of the blocked cells.
3. **Point Processing**: The start point (1, 1), blocked cells, and end point (h, w) are collected into a list and sorted by row and then column to ensure processing in order.
4. **Dynamic Programming**:
   - For each point, the total paths from (1, 1) to that point without considering obstacles is computed using the binomial coefficient.
   - Paths passing through any preceding blocked cells are subtracted to ensure only valid paths are counted.
5. **Modulo Handling**: Results are adjusted to remain within the bounds of \(10^9 + 7\), handling negative values