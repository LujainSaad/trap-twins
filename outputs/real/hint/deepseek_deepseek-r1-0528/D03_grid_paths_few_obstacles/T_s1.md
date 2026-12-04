To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding certain blocked cells. The grid can be very large (up to 10^5 x 10^5), but the number of blocked cells is limited (up to 2000). 

### Approach
1. **Problem Analysis**: The problem involves counting paths in a grid with blocked cells. The key insight is that without any blocked cells, the number of paths from (1, 1) to (h, w) is given by the binomial coefficient C(h + w - 2, h - 1), which represents the number of ways to choose (h - 1) down moves out of (h + w - 2) total moves. However, with blocked cells, we need to subtract paths that pass through any blocked cell.

2. **Dynamic Programming with Inclusion-Exclusion**: We use dynamic programming to handle blocked cells. The idea is to process each blocked cell in a sorted order (by row, then column) and compute the number of paths from (1, 1) to that cell without passing through any other blocked cell. This is done by:
   - **Initial Path Calculation**: For each blocked cell (r, c), compute the number of paths from (1, 1) to (r, c) without considering other blocked cells (using binomial coefficients).
   - **Subtracting Paths Through Earlier Blocked Cells**: For each blocked cell, subtract paths that pass through any earlier blocked cell (in sorted order) to ensure we only count paths that reach the current cell without passing through any other blocked cell.
   - **Adjusting Total Paths**: Subtract the number of paths passing through each blocked cell from the total paths (from (1, 1) to (h, w)) to get the final count of valid paths.

3. **Efficiency**: Precompute factorials and inverse factorials modulo 10^9 + 7 to efficiently compute binomial coefficients. The sorting of blocked cells takes O(k log k) time, and processing each blocked cell involves O(k) operations per cell, leading to an overall O(k^2) time complexity, which is feasible since k is up to 2000.

### Solution Code
```python
MOD = 10**9 + 7
max_n = 200000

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
        
    blocked.sort(key=lambda x: (x[0], x[1]))
    
    total = nCr(h + w - 2, h - 1)
    
    n_blocked = len(blocked)
    dp = [0] * n_blocked
    
    for i in range(n_blocked):
        r, c = blocked[i]
        dp[i] = nCr(r + c - 2, r - 1)
        
        for j in range(i):
            rj, cj = blocked[j]
            if rj == r and cj > c:
                break
            if rj <= r and cj <= c:
                dr = r - rj
                dc = c - cj
                ways = nCr(dr + dc, dr)
                dp[i] = (dp[i] - dp[j] * ways) % MOD
                
        dr_end = h - r
        dc_end = w - c
        ways_to_end = nCr(dr_end + dc_end, dr_end)
        total = (total - dp[i] * ways_to_end) % MOD
        
    total %= MOD
    if total < 0:
        total += MOD
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Precomputation**: Factorials and their modular inverses up to 200,000 are precomputed to efficiently calculate binomial coefficients using the formula C(n, k) = n! / (k! * (n - k)!).
2. **Reading Input**: The grid dimensions