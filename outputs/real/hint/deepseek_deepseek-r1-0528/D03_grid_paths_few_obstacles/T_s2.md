To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding certain blocked cells. The grid can be very large (up to 10^5 x 10^5), but the number of blocked cells is limited (up to 2000). 

### Approach
1. **Precomputation of Factorials and Inverse Factorials**: 
   - We precompute factorials and their modular inverses up to 200,000 (since the maximum path length is h + w - 2) using Fermat's Little Theorem for efficient computation of binomial coefficients (nCr) modulo \(10^9 + 7\).

2. **Path Calculation**:
   - The number of paths from (x1, y1) to (x2, y2) without any obstacles is given by the binomial coefficient \(C((x2 - x1) + (y2 - y1), (x2 - x1))\). This is derived from the combinatorial problem of arranging right and down moves.

3. **Dynamic Programming with Inclusion-Exclusion**:
   - **Sorting Blocked Cells**: The blocked cells are sorted by their row and column to process them in order, ensuring that any cell processed later cannot be reached from a cell processed earlier if it's not in the path.
   - **DP Array Initialization**: For each blocked cell, we compute the number of valid paths from (1, 1) to that cell without passing through any other blocked cells. This is done by subtracting paths that pass through any previously processed blocked cells.
   - **Final Path Calculation**: The total paths from (1, 1) to (h, w) is computed by subtracting paths that pass through any blocked cell, using the DP values computed earlier.

### Solution Code
```python
MOD = 10**9 + 7
max_n = 200000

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

def paths(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    if dx < 0 or dy < 0:
        return 0
    return nCr(dx + dy, dx)

import sys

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
    
    obstacles.sort(key=lambda x: (x[0], x[1]))
    
    dp = [0] * k
    
    for i in range(k):
        r_i, c_i = obstacles[i]
        total = paths(1, 1, r_i, c_i)
        for j in range(i):
            r_j, c_j = obstacles[j]
            p_val = paths(r_j, c_j, r_i, c_i)
            total = (total - dp[j] * p_val) % MOD
        dp[i] = total
    
    ans = paths(1, 1, h, w)
    for i in range(k):
        r_i, c_i = obstacles[i]
        p_val = paths(r_i, c_i, h, w)
        ans = (ans - dp[i] * p_val) % MOD
    
    ans %= MOD
    if ans < 0:
        ans += MOD
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Precomputation**:
   - Factorials and their modular inverses up to 200,000 are precomputed to efficiently calculate binomial coefficients (nCr) modulo \(10^9 + 7\).

2. **Path Calculation**:
   - The `paths` function calculates the number of paths between two points (x1, y1) and (x2, y2) using the binomial coefficient \(C((x2 - x1) + (y2 - y1), (x2 - x1))\).

3. **Dynamic Programming**:
   - **Sorting Blocked Cells**: Blocked cells are sorted by row and then column to process them in order, ensuring dependencies are handled correctly.
   - **DP Array**: For each blocked cell, the number of valid paths from (1, 1) to that cell is computed by subtracting paths passing through any earlier blocked cells.
   - **Final Answer Calculation**: The total paths from (1, 1) to (h, w) is adjusted by subtracting paths passing through any blocked cell, using the DP values.

This approach efficiently handles the constraints by leveraging combinatorial mathematics and dynamic programming, ensuring optimal performance even for large grids with a limited number of blocked cells.