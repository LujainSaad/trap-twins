
To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding certain blocked cells. The solution involves dynamic programming combined with combinatorial mathematics to efficiently compute the number of valid paths modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The grid has dimensions \(h \times w\), and \(k\) cells are blocked. The goal is to count all possible paths from (1, 1) to (h, w) without passing through any blocked cells. The solution leverages combinatorial mathematics to compute path counts and dynamic programming to subtract paths that pass through blocked cells.

2. **Key Insight**: The number of paths from (1, 1) to any cell (r, c) without blocked cells is given by the binomial coefficient \(C(r + c - 2, r - 1)\). However, if there are blocked cells, we use inclusion-exclusion principle: subtract paths that pass through any blocked cell from the total paths, then add back paths that pass through two blocked cells, etc. This is efficiently handled by processing blocked cells in a sorted order and dynamically adjusting path counts.

3. **Algorithm Selection**:
   - **Precomputation**: Precompute factorial and inverse factorial arrays up to \(h + w\) to efficiently compute binomial coefficients modulo \(10^9 + 7\).
   - **Sorting**: Sort all blocked cells and the target cell (h, w) by their coordinate sums (r + c) and then by row (r) to process them in an order where any cell that could block another comes first.
   - **Dynamic Programming**: For each cell in the sorted list, compute the total paths to that cell without considering blocked cells, then subtract paths that pass through any earlier processed blocked cell in the rectangle from (1, 1) to the current cell.

4. **Complexity Analysis**:
   - **Precomputation**: \(O(h + w)\) for factorial arrays, feasible since \(h, w \leq 10^5\).
   - **Sorting**: \(O(k \log k)\) for sorting \(k\) blocked cells and the target.
   - **Dynamic Programming**: \(O(k^2)\) for processing each cell against all earlier cells, feasible since \(k \leq 2000\).

### Solution Code
```python
mod = 10**9 + 7
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    blocks = []
    idx = 3
    for i in range(k):
        r = int(data[idx])
        c = int(data[idx + 1])
        idx += 2
        blocks.append((r, c))
    
    N = h + w
    fact = [1] * (N + 1)
    inv_fact = [1] * (N + 1)
    
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % mod
        
    inv_fact[N] = pow(fact[N], mod - 2, mod)
    for i in range(N, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % mod
        
    def nCr(n, r):
        if r < 0 or r > n:
            return 0
        return fact[n] * inv_fact[r] % mod * inv_fact[n - r] % mod
        
    points = blocks + [(h, w)]
    points.sort(key=lambda x: (x[0] + x[1], x[0]))
    
    n_pts = len(points)
    dp = [0] * n_pts
    
    for i in range(n_pts):
        r_i, c_i = points[i]
        total_steps = r_i + c_i - 2
        down_steps = r_i - 1
        dp[i] = nCr(total_steps, down_steps)
        
        for j in range(i):
            r_j, c_j = points[j]
            if r_j <= r_i and c_j <= c_i:
                steps_between = (r_i - r_j) + (c_i - c_j)
                down_between = r_i - r_j
                ways = nCr(steps_between, down_between)
                dp[i] = (dp[i] - dp[j] * ways) % mod
                
        dp[i] %= mod
        if dp[i] < 0:
            dp[i] += mod
            
    print(dp[-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Factorial Precomputation**: Factorial and inverse factorial arrays up to \(h + w\) are precomputed to enable quick binomial coefficient calculations.
3. **Blocked Cells Processing**: The blocked cells and the target cell (h, w) are sorted by their coordinate sums (r + c) and then by row (r) to ensure processing in an order where any cell that could block another is processed first.
4. **Dynamic Programming**:
   - For each cell in the sorted list, compute the total paths to that cell without considering blocked cells using the binomial coefficient.
   - Subtract paths that pass through any earlier processed blocked cell in the rectangle from (1, 1) to the current cell. This adjustment ensures only valid paths are counted.
5. **Output**: The result for the target cell (h, w) is printed, representing the number of valid paths modulo \(10^9 + 7\).

This approach efficiently handles the constraints by leveraging combinatorial mathematics and dynamic programming to avoid the high computational cost of a brute-force solution.