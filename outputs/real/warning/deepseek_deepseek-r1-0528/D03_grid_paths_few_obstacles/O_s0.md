To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding certain blocked cells. The solution involves dynamic programming combined with combinatorial mathematics to efficiently compute the number of valid paths modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The problem requires counting paths in a grid from (1, 1) to (h, w) with movements restricted to right or down. The presence of blocked cells (which cannot be entered) adds complexity, as paths passing through any blocked cell are invalid.
2. **Key Insight**: The number of paths from (1, 1) to (r, c) without any blocks is given by the binomial coefficient \(C(r + c - 2, r - 1)\). However, with blocked cells, we need to subtract paths that pass through any blocked cell.
3. **Dynamic Programming with Obstacles**: 
   - **Preprocessing**: Precompute factorial and inverse factorial values modulo \(10^9 + 7\) up to \(N = 2000\) (since the maximum path length is \(h + w - 2 \leq 1998\) for \(h, w \leq 1000\)).
   - **Handling Blocked Cells**: Include the start, all blocked cells, and the destination in a list. Sort this list by row and then column to process cells in order.
   - **DP Array Calculation**: For each cell in the sorted list, compute the number of valid paths to that cell by:
     - Calculating the total paths without considering blocks.
     - Subtracting paths that pass through any earlier blocked cell (using precomputed values to avoid recomputation).
4. **Result Extraction**: The value at the destination cell (last in the sorted list) gives the number of valid paths modulo \(10^9 + 7\).

### Solution Code
```python
MOD = 10**9 + 7
N_max = 2000

fact = [1] * (N_max + 1)
inv_fact = [1] * (N_max + 1)

for i in range(1, N_max + 1):
    fact[i] = fact[i - 1] * i % MOD

inv_fact[N_max] = pow(fact[N_max], MOD - 2, MOD)
for i in range(N_max, 0, -1):
    inv_fact[i - 1] = inv_fact[i] * i % MOD

def nCr(n, r):
    if r < 0 or r > n:
        return 0
    return fact[n] * inv_fact[r] % MOD * inv_fact[n - r] % MOD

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
    
    points = [(1, 1)] + blocked + [(h, w)]
    n = len(points)
    is_obstacle = [False] * n
    for i in range(1, n - 1):
        is_obstacle[i] = True
        
    points.sort(key=lambda x: (x[0], x[1]))
    
    dp = [0] * n
    for i in range(n):
        r, c = points[i]
        total = nCr(r + c - 2, r - 1)
        for j in range(i):
            if is_obstacle[j]:
                rj, cj = points[j]
                if rj <= r and cj <= c:
                    dr = r - rj
                    dc = c - cj
                    ways = nCr(dr + dc, dr)
                    total = (total - dp[j] * ways) % MOD
        dp[i] = total % MOD
        
    ans = dp[n - 1] % MOD
    if ans < 0:
        ans += MOD
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Precomputation**: Factorial and inverse factorial arrays up to \(N = 2000\) are precomputed to efficiently calculate binomial coefficients modulo \(10^9 + 7\).
2. **Input Handling**: The grid dimensions \(h\) and \(w\), and the number of blocked cells \(k\) are read. The blocked cell coordinates are stored in a list.
3. **Point List Construction**: The start (1, 1), all blocked cells, and the destination (h, w) are combined into a single list and sorted by row and column to ensure processing in order.
4. **Dynamic Programming**:
   - For each point, the total paths from (1, 1) to that point (ignoring blocks) is computed using the binomial coefficient.
   - Paths passing through any earlier blocked cell are subtracted to ensure only valid paths are counted.
5. **Result Extraction**: The value at the destination point in the DP array gives the number of valid paths modulo \(10^9 + 7\), adjusted for negative values if necessary.

This approach efficiently handles the constraints by leveraging combinatorial mathematics and dynamic programming, ensuring optimal performance even for the upper limits of the problem constraints.