To solve this problem, we need to count the number of paths from the top-left corner (1, 1) to the bottom-right corner (h, w) of a grid, moving only right or down, while avoiding certain blocked cells. The solution involves dynamic programming combined with combinatorial mathematics to efficiently compute the number of valid paths modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The grid has dimensions \(h \times w\) with \(k\) blocked cells. The goal is to count all possible paths from (1, 1) to (h, w) without passing through any blocked cells. The movement is restricted to right or down directions only.
2. **Key Insight**: The number of paths from (1, 1) to any cell (r, c) without blocked cells can be computed using combinatorial mathematics as \(C((r-1) + (c-1), (r-1))\), where \(C(n, k)\) is the binomial coefficient.
3. **Dynamic Programming with Obstacles**: To handle blocked cells, we use dynamic programming. We process all blocked cells and the destination cell (h, w) in sorted order (by row then column). For each point, we compute the number of valid paths to that point by subtracting paths that pass through any earlier blocked cells.
4. **Inclusion-Exclusion Principle**: For each point (r_i, c_i), the number of valid paths is the total paths from (1, 1) to (r_i, c_i) minus the sum of paths that pass through any earlier blocked cell (r_j, c_j) multiplied by the paths from (r_j, c_j) to (r_i, c_i).
5. **Precomputation**: We precompute factorial and inverse factorial values up to 2000 (since the maximum path length is \(h + w - 2 \leq 2000\)) to efficiently compute binomial coefficients modulo \(10^9 + 7\).

### Solution Code
```python
import sys

mod = 10**9 + 7
max_fact = 2000

fact = [1] * (max_fact + 1)
inv_fact = [1] * (max_fact + 1)

for i in range(1, max_fact + 1):
    fact[i] = fact[i - 1] * i % mod

inv_fact[max_fact] = pow(fact[max_fact], mod - 2, mod)
for i in range(max_fact, 0, -1):
    inv_fact[i - 1] = inv_fact[i] * i % mod

def nCr(n, r):
    if r < 0 or r > n:
        return 0
    return fact[n] * inv_fact[r] % mod * inv_fact[n - r] % mod

def path_count(r1, c1, r2, c2):
    dr = r2 - r1
    dc = c2 - c1
    if dr < 0 or dc < 0:
        return 0
    return nCr(dr + dc, dr)

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    
    h = int(data[0])
    w = int(data[1])
    k = int(data[2])
    obstacles = []
    index = 3
    for i in range(k):
        r = int(data[index])
        c = int(data[index + 1])
        index += 2
        obstacles.append((r, c))
    
    points = obstacles + [(h, w)]
    points.sort(key=lambda x: (x[0], x[1]))
    
    n = len(points)
    dp = [0] * n
    
    for i in range(n):
        r_i, c_i = points[i]
        total = path_count(1, 1, r_i, c_i)
        subtract = 0
        for j in range(i):
            r_j, c_j = points[j]
            ways = path_count(r_j, c_j, r_i, c_i)
            subtract = (subtract + dp[j] * ways) % mod
        
        dp[i] = (total - subtract) % mod
    
    print(dp[-1] % mod)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Precomputation**: Factorials and their modular inverses up to 2000 are precomputed to efficiently calculate binomial coefficients using Fermat's Little Theorem.
2. **Reading Input**: The input is read and parsed into grid dimensions \(h\) and \(w\), the number of blocked cells \(k\), and their coordinates.
3. **Processing Points**: The blocked cells and the destination cell (h, w) are combined into a list and sorted by row and then column to process them in order.
4. **Dynamic Programming**: For each point in the sorted list:
   - **Total Paths Calculation**: The total paths from (1, 1) to the current point without considering obstacles is computed using the binomial coefficient.
   - **Subtracting Invalid Paths**: For each earlier processed point (blocked cell), the paths passing through that cell are subtracted from the total paths. This uses the precomputed binomial coefficients for segments between points.
5. **Output**: The result for the destination cell (h, w) is printed, which is stored as the last element in the dynamic programming array.

This approach efficiently handles the constraints by leveraging combinatorial mathematics and dynamic programming to avoid blocked cells, ensuring optimal performance even for the upper limits of the problem constraints.