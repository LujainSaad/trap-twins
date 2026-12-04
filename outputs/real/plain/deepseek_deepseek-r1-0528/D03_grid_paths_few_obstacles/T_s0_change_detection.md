
This problem is a variation of the well-known **Grid Paths with Obstacles** problem. The classic problem involves counting the number of paths from the top-left corner to the bottom-right corner of a grid, moving only right or down, while avoiding obstacles. 

### Key Differences in This Version:
1. **Grid Size Constraints**:
   - **Classic**: Typically solved for smaller grids (e.g., up to 100x100) using dynamic programming with O(n²) complexity.
   - **This Version**: Grid dimensions can be as large as 10⁵x10⁵, making a standard DP approach infeasible due to O(h*w) complexity.

2. **Obstacle Handling**:
   - **Classic**: Obstacles are handled within the DP table by setting their values to zero during iteration.
   - **This Version**: Only up to 2000 obstacles are present, allowing for an optimized combinatorial approach using inclusion-exclusion principles and precomputed factorials.

3. **Algorithmic Approach**:
   - **Classic**: Uses iterative DP over the entire grid.
   - **This Version**: Leverages combinatorial mathematics (binomial coefficients) and dynamic programming over obstacles only, reducing complexity to O(k²).

### Solution Code:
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

### Explanation:
1. **Precomputation**:
   - Factorials and their modular inverses up to 200,000 are precomputed to efficiently calculate binomial coefficients (nCr) modulo 10⁹+7.

2. **Path Calculation**:
   - The function `n_paths` computes the number of paths between two grid points (r1, c1) and (r2, c2) using binomial coefficients.

3. **Input Handling**:
   - Reads grid dimensions (h, w) and blocked cells. The blocked cells are sorted to process them in order.

4. **Dynamic Programming**:
   - For each blocked cell, compute valid paths from the start to that cell without passing through earlier blocked cells. This uses inclusion-exclusion to subtract paths that pass through any previous blocked cell.

5. **Result Calculation**:
   - The total valid paths are obtained by subtracting paths passing through any blocked cell from the total paths (start to end), adjusted modulo 10⁹+7.

This approach efficiently handles large grids by focusing computation only on the blocked cells, leveraging combinatorial mathematics for path counting.