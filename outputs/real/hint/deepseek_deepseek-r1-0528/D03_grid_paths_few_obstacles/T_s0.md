To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, avoiding certain blocked cells. The movement is restricted to only right or down directions. Given the constraints where the grid can be as large as \(10^5 \times 10^5\) but the number of blocked cells \(k\) is at most 2000, we use dynamic programming combined with combinatorial mathematics to efficiently compute the result.

### Approach
1. **Problem Analysis**: The problem involves counting paths in a grid from (1, 1) to (h, w) while avoiding blocked cells. The key insight is leveraging combinatorial mathematics to compute the number of paths between two points without obstacles and then using dynamic programming to subtract paths that pass through any blocked cells.

2. **Combinatorial Precomputation**: We precompute factorials and their modular inverses up to \(h + w\) to efficiently compute binomial coefficients (nCr) modulo \(10^9 + 7\). This allows us to quickly determine the number of paths between any two points in the grid.

3. **Dynamic Programming Setup**: We process all blocked cells and the destination point (h, w) in a sorted order (by row and then column). For each point, we compute the number of valid paths from (1, 1) to that point by subtracting paths that pass through any earlier processed points (blocked cells).

4. **Inclusion-Exclusion Principle**: For each point \(i\), the initial path count from (1, 1) to \(i\) is given by the binomial coefficient. We then subtract paths that pass through any point \(j\) (processed before \(i\)) multiplied by the paths from \(j\) to \(i\).

5. **Result Extraction**: The result for the destination (h, w) is derived from the dynamic programming array after processing all points, giving the number of valid paths modulo \(10^9 + 7\).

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
    
    n_max = h + w
    fact = [1] * (n_max + 1)
    inv_fact = [1] * (n_max + 1)
    
    for i in range(1, n_max + 1):
        fact[i] = fact[i - 1] * i % MOD
    
    inv_fact[n_max] = pow(fact[n_max], MOD - 2, MOD)
    for i in range(n_max, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD

    def nCr(n, r):
        if r < 0 or r > n:
            return 0
        return fact[n] * inv_fact[r] % MOD * inv_fact[n - r] % MOD

    def total_paths(r1, c1, r2, c2):
        dr = r2 - r1
        dc = c2 - c1
        if dr < 0 or dc < 0:
            return 0
        return nCr(dr + dc, dr)
    
    points = blocked + [(h, w)]
    points.sort()
    n_points = len(points)
    dp = [0] * n_points

    for i in range(n_points):
        r, c = points[i]
        dp[i] = total_paths(1, 1, r, c)
        for j in range(i):
            rj, cj = points[j]
            ways = total_paths(rj, cj, r, c)
            dp[i] = (dp[i] - dp[j] * ways) % MOD
        dp[i] %= MOD

    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first three values are grid dimensions \(h\), \(w\), and the number of blocked cells \(k\). The subsequent lines list the blocked cells.

2. **Factorial Precomputation**: Factorials and their modular inverses up to \(h + w\) are precomputed to facilitate quick binomial coefficient calculations. This uses Fermat's Little Theorem for modular inverses under prime modulus \(10^9 + 7\).

3. **Path Calculation**: The function `total_paths` computes the number of paths between two points using binomial coefficients, ensuring movements are only right or down.

4. **Dynamic Programming**: The blocked cells and the destination (h, w) are processed in sorted order. For each point, the valid paths from (1, 1) are computed by subtracting paths that pass through any earlier processed blocked cells.

5. **Result Output**: The result for the destination (h, w) is the last value in the dynamic programming array, printed modulo \(10^9 + 7\).

This approach efficiently handles the large grid size by focusing on the blocked cells and using combinatorial mathematics to compute path counts dynamically, ensuring optimal performance.