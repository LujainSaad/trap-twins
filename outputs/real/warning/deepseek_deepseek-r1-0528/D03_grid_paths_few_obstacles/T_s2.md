To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding certain blocked cells. The solution involves dynamic programming combined with combinatorial mathematics to efficiently compute the result modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The grid has dimensions \(h \times w\) with \(k\) blocked cells. The movement is restricted to right or down directions. The start (1, 1) and end (h, w) are never blocked. The challenge is to count all valid paths avoiding blocked cells.
2. **Combinatorial Precomputation**: Precompute factorial and inverse factorial arrays up to \(h + w\) to efficiently compute combinations (nCr) using modular arithmetic.
3. **Dynamic Programming Setup**: 
   - **Sort Blocked Cells**: Sort the blocked cells (and the end point) by row and then by column to process them in order.
   - **DP Array Initialization**: For each point (including the end), compute the number of paths from the start to that point without passing through any earlier blocked cells. This involves:
     - Calculating the total paths from (1, 1) to the current point.
     - Subtracting paths that pass through any earlier blocked cell (processed in sorted order) multiplied by the paths from that blocked cell to the current point.
4. **Result Extraction**: The value at the end point in the DP array gives the number of valid paths modulo \(10^9 + 7\).

### Solution Code
```python
MOD = 10**9 + 7

import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    blocked = []
    idx = 3
    for i in range(k):
        r = int(data[idx])
        c = int(data[idx + 1])
        idx += 2
        blocked.append((r, c))
    
    blocked.sort(key=lambda x: (x[0], x[1]))
    points = blocked
    points.append((h, w))
    n = len(points)
    
    max_n = h + w
    fact = [1] * (max_n + 1)
    inv_fact = [1] * (max_n + 1)
    
    for i in range(1, max_n + 1):
        fact[i] = fact[i - 1] * i % MOD
        
    inv_fact[max_n] = pow(fact[max_n], MOD - 2, MOD)
    for i in range(max_n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
        
    def nCr(n, r):
        if r < 0 or r > n:
            return 0
        return fact[n] * inv_fact[r] % MOD * inv_fact[n - r] % MOD
        
    def get_path(r1, c1, r2, c2):
        dr = r2 - r1
        dc = c2 - c1
        if dr < 0 or dc < 0:
            return 0
        return nCr(dr + dc, dr)
        
    dp = [0] * n
    for i in range(n):
        r_i, c_i = points[i]
        dp[i] = get_path(1, 1, r_i, c_i)
        for j in range(i):
            r_j, c_j = points[j]
            if c_j <= c_i:
                seg = get_path(r_j, c_j, r_i, c_i)
                dp[i] = (dp[i] - dp[j] * seg) % MOD
                
    ans = dp[n - 1] % MOD
    if ans < 0:
        ans += MOD
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Sorting Blocked Cells**: The blocked cells and the end point are sorted by row and then column to process them in a top-left to bottom-right order.
3. **Factorial Precomputation**: Factorial and inverse factorial arrays up to \(h + w\) are precomputed to enable efficient combination calculations (nCr) using modular arithmetic.
4. **Dynamic Programming**:
   - For each point, the total paths from the start (1, 1) to the point are computed using the precomputed combinations.
   - Paths passing through any earlier blocked cell are subtracted to ensure only valid paths are counted.
5. **Result Handling**: The result for the end point (h, w) is adjusted to ensure it is non-negative and printed modulo \(10^9 + 7\).

This approach efficiently handles the constraints by leveraging combinatorial mathematics and dynamic programming, ensuring optimal performance even for large grids.