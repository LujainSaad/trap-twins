To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding certain blocked cells. The solution leverages combinatorial mathematics and dynamic programming to efficiently handle the constraints, especially given that the grid dimensions can be very large (up to 10^5) but the number of blocked cells is small (up to 2000).

### Approach
1. **Precomputation of Factorials and Inverse Factorials**: 
   - We precompute factorials and their modular inverses up to a sufficiently large number (200,000) to efficiently compute combinations (nCr) using modular arithmetic. This allows us to quickly calculate the number of paths between any two points without obstacles.

2. **Path Calculation Without Obstacles**:
   - The number of paths from (1, 1) to (h, w) without any obstacles is given by the combination formula C(h + w - 2, h - 1) modulo 10^9 + 7.

3. **Handling Blocked Cells**:
   - We sort the blocked cells in order of their row and column to process them in a specific sequence.
   - For each blocked cell, we compute the number of valid paths from (1, 1) to that cell that do not pass through any other blocked cell. This is done using dynamic programming where we subtract paths that pass through any previously processed blocked cells.
   - The total number of invalid paths (those passing through any blocked cell) is then computed by summing the products of paths to each blocked cell and paths from that cell to (h, w).

4. **Result Calculation**:
   - The final result is obtained by subtracting the number of invalid paths from the total paths without obstacles, all computed modulo 10^9 + 7.

### Solution Code
```python
mod = 10**9 + 7

import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    obstacles = []
    idx = 3
    for i in range(k):
        r = int(data[idx])
        c = int(data[idx + 1])
        obstacles.append((r, c))
        idx += 2
        
    maxN = 200010
    fact = [1] * (maxN + 1)
    inv_fact = [1] * (maxN + 1)
    
    for i in range(1, maxN + 1):
        fact[i] = fact[i - 1] * i % mod
        
    inv_fact[maxN] = pow(fact[maxN], mod - 2, mod)
    for i in range(maxN, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % mod
        
    def nCr(n, r):
        if r < 0 or r > n:
            return 0
        return fact[n] * inv_fact[r] % mod * inv_fact[n - r] % mod
        
    def path(a, b):
        r1, c1 = a
        r2, c2 = b
        if r1 <= r2 and c1 <= c2:
            steps = (r2 - r1) + (c2 - c1)
            return nCr(steps, r2 - r1)
        else:
            return 0
            
    total_paths = path((1, 1), (h, w))
    
    obstacles.sort(key=lambda x: (x[0], x[1]))
    
    dp = [0] * k
    for i in range(k):
        r_i, c_i = obstacles[i]
        dp[i] = path((1, 1), (r_i, c_i))
        for j in range(i):
            r_j, c_j = obstacles[j]
            if r_j <= r_i and c_j <= c_i:
                seg = path((r_j, c_j), (r_i, c_i))
                dp[i] = (dp[i] - dp[j] * seg) % mod
                
    bad = 0
    for i in range(k):
        r_i, c_i = obstacles[i]
        seg = path((r_i, c_i), (h, w))
        bad = (bad + dp[i] * seg) % mod
        
    ans = (total_paths - bad) % mod
    if ans < 0:
        ans += mod
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Precomputation**:
   - Factorials and their modular inverses up to 200,010 are precomputed to facilitate efficient combination calculations (nCr) using Fermat's Little Theorem for modular inverses.

2. **Reading Input**:
   - The grid dimensions (h, w) and the number of blocked cells (k) are read. The blocked cell coordinates are stored in a list.

3. **Path Calculation**:
   - The `path` function calculates the number of paths between two points (a to b) using the combination formula C((r2 - r1) + (c2 - c1), (r2 - r1)), which represents the number of ways to arrange the right and down moves.

4. **Dynamic Programming for Blocked Cells**:
   - Blocked cells are sorted by row and then column. For each blocked cell, the algorithm computes the number of valid paths to it by subtracting paths that pass through any earlier blocked cells (processed in order).

5. **Result Calculation**:
   - The total invalid paths (those passing through any blocked cell) are summed. The result is derived by subtracting invalid paths from the total paths (without obstacles) and adjusting for negative values using modulo arithmetic.

This approach efficiently handles the large grid size by focusing on the blocked cells and using combinatorial mathematics with dynamic programming to avoid unnecessary computations.