To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding certain blocked cells. The solution involves combinatorial mathematics and dynamic programming to efficiently handle the constraints, especially given that the grid dimensions can be very large (up to 10^5) but the number of blocked cells is relatively small (up to 2000).

### Approach
1. **Precomputation of Factorials and Inverse Factorials**: 
   - We precompute factorials and their modular inverses up to the maximum required value (200,000) to efficiently compute binomial coefficients (nCr) modulo \(10^9 + 7\). This allows us to quickly determine the number of paths between any two points without blocked cells.

2. **Path Calculation Without Blocked Cells**:
   - The number of paths from (1, 1) to (h, w) without any blocked cells is given by the binomial coefficient \(C(h + w - 2, h - 1)\), which represents the number of ways to arrange \(h-1\) down moves and \(w-1\) right moves.

3. **Dynamic Programming for Blocked Cells**:
   - We sort the blocked cells in row-major order (by row, then by column). For each blocked cell, we compute the number of valid paths from (1, 1) to that cell that do not pass through any other blocked cells. This is done by subtracting paths that pass through any previously processed blocked cells.
   - Specifically, for each blocked cell \(i\) at (r_i, c_i), we start with the total paths to (r_i, c_i) and subtract paths that pass through any blocked cell \(j\) (processed before \(i\)) that lies in the rectangle from (1, 1) to (r_i, c_i).

4. **Subtracting Bad Paths**:
   - We calculate the total number of invalid paths (those passing through any blocked cell) by summing, for each blocked cell, the product of the paths to that cell (without passing through earlier blocked cells) and the paths from that cell to (h, w).
   - The final result is the total paths minus the invalid paths, modulo \(10^9 + 7\).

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

def n_paths(r1, c1, r2, c2):
    dr = r2 - r1
    dc = c2 - c1
    if dr < 0 or dc < 0:
        return 0
    n = dr + dc
    return fact[n] * inv_fact[dr] % MOD * inv_fact[dc] % MOD

def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    blocked = []
    index = 3
    for i in range(k):
        r = int(data[index])
        c = int(data[index + 1])
        index += 2
        blocked.append((r, c))
    
    blocked.sort()
    
    total = n_paths(1, 1, h, w)
    
    n_blocks = len(blocked)
    dp = [0] * n_blocks
    for i in range(n_blocks):
        r_i, c_i = blocked[i]
        dp[i] = n_paths(1, 1, r_i, c_i)
        for j in range(i):
            r_j, c_j = blocked[j]
            if r_j <= r_i and c_j <= c_i:
                ways = n_paths(r_j, c_j, r_i, c_i)
                dp[i] = (dp[i] - dp[j] * ways) % MOD
    
    bad = 0
    for i in range(n_blocks):
        r_i, c_i = blocked[i]
        ways = n_paths(r_i, c_i, h, w)
        bad = (bad + dp[i] * ways) % MOD
    
    ans = (total - bad) % MOD
    if ans < 0:
        ans += MOD
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Precomputation**:
   - Factorials and their modular inverses up to 200,000 are precomputed to facilitate efficient binomial coefficient calculations using the formula \(C(n, k) = \frac{n!}{k!(n-k)!} \mod 10^9 + 7\).

2. **Reading Input**:
   - The grid dimensions (h, w) and the number of blocked cells (k) are read. The blocked cells are stored in a list.

3. **Sorting Blocked Cells**:
   - The blocked cells are sorted by row and then by column to process them in order, ensuring that any cell processed earlier is either above or to the left of the current cell.

4. **Total Paths Calculation**:
   - The total number of paths from (1, 1) to (h, w) without considering any blocked cells is computed using the binomial coefficient \(C(h + w - 2, h - 1)\).

5. **Dynamic Programming for Blocked Cells**:
   - For each blocked cell, the number of valid paths to reach it without passing through any other blocked cells is computed. This involves subtracting paths that pass through any previously processed blocked cells.

6. **Invalid Paths Calculation**:
   - The total number of invalid paths (those passing through any blocked cell) is computed by summing, for each blocked cell, the product of paths to that cell (without passing through earlier blocked cells) and paths from that cell to (h, w).

7. **Result Calculation**:
   - The final result is obtained by subtracting the invalid paths from the total paths, adjusted to be non-negative modulo \(10^9 + 7\).

This approach efficiently handles the constraints by leveraging combinatorial mathematics and dynamic programming, ensuring optimal performance even for large grid sizes with a moderate number of blocked cells.