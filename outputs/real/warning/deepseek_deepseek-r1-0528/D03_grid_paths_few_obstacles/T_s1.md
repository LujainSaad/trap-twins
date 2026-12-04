To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding certain blocked cells. The solution involves combinatorial mathematics and dynamic programming to efficiently handle the constraints, especially since the grid can be very large (up to 10^5 rows or columns), but the number of blocked cells is limited (up to 2000).

### Approach
1. **Combinatorial Path Counting**: The total number of paths from (1, 1) to (h, w) without any blocked cells is given by the combinatorial formula \( C(h + w - 2, h - 1) \), which represents the number of ways to choose \( h-1 \) down moves out of \( h+w-2 \) total moves.
2. **Handling Blocked Cells**: For each blocked cell, we compute the number of paths that pass through it without passing through any other blocked cells earlier in the path. This involves:
   - **Sorting Blocked Cells**: We sort the blocked cells in order of their row and column to process them in a sequence where any cell that could be encountered before another is processed first.
   - **Dynamic Programming (DP)**: For each blocked cell \( (r_i, c_i) \), we calculate the number of valid paths to \( (r_i, c_i) \) by subtracting paths that pass through any earlier blocked cell \( (r_j, c_j) \) (where \( r_j \leq r_i \) and \( c_j \leq c_i \)) multiplied by the paths from \( (r_j, c_j) \) to \( (r_i, c_i) \).
3. **Adjusting Total Paths**: Subtract from the total paths the sum of paths that pass through any blocked cell multiplied by the paths from that blocked cell to the destination \( (h, w) \).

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
    index = 3
    for i in range(k):
        r = int(data[index])
        c = int(data[index + 1])
        index += 2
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
        
    total_paths = nCr(h + w - 2, h - 1)
    
    if k > 0:
        blocked.sort(key=lambda x: (x[0], x[1]))
        dp = [0] * k
        for i in range(k):
            r, c = blocked[i]
            ways = nCr(r + c - 2, r - 1)
            for j in range(i):
                rj, cj = blocked[j]
                if rj <= r and cj <= c:
                    dr = r - rj
                    dc = c - cj
                    ways = (ways - dp[j] * nCr(dr + dc, dr)) % MOD
            dp[i] = ways % MOD
            
        ans = total_paths
        for i in range(k):
            r, c = blocked[i]
            dr = h - r
            dc = w - c
            paths_from_block = nCr(dr + dc, dr)
            ans = (ans - dp[i] * paths_from_block) % MOD
        ans %= MOD
        if ans < 0:
            ans += MOD
        print(ans)
    else:
        print(total_paths)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read and parsed into grid dimensions \( h \) (rows) and \( w \) (columns), and \( k \) (number of blocked cells). The blocked cells are stored in a list.
2. **Factorial Precomputation**: Factorials and their modular inverses up to \( h + w \) are precomputed to efficiently compute combinations using Fermat's Little Theorem for modular inverses.
3. **Total Paths Calculation**: The total number of paths from (1, 1) to (h, w) without any blocked cells is computed using the combination formula \( C(h + w - 2, h - 1) \).
4. **Processing Blocked Cells**:
   - **Sorting**: Blocked cells are sorted by row and then column to ensure processing in topological order.
   - **Dynamic Programming**: For each blocked cell, the number of valid paths to it is computed by subtracting paths that pass through any earlier blocked cell.
5. **Adjusting for Blocked Paths**: The total paths are adjusted by subtracting paths that pass through any blocked cell, multiplied by the paths from that cell to the destination.
6. **Output**: The result is printed modulo \( 10^9 + 7 \), ensuring non-negativity.

This approach efficiently handles the constraints by leveraging combinatorial mathematics and dynamic programming, focusing only on the blocked cells rather than the entire grid.