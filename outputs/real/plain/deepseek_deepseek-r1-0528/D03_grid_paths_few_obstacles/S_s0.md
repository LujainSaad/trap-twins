To solve this problem, we need to count the number of paths a robot can take from the start cell (1, 1) to the end cell (h, w) in a grid of size h x w, moving only right or down, while avoiding k obstacle cells. The solution involves combinatorial mathematics and dynamic programming to efficiently compute the number of valid paths modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The robot can only move right or down, so any path from (1, 1) to (h, w) consists of exactly \(h + w - 2\) moves: \(h - 1\) down moves and \(w - 1\) right moves. Without obstacles, the number of paths is given by the binomial coefficient \(C(h + w - 2, h - 1)\). However, the presence of obstacles requires adjusting this count by subtracting paths that pass through any obstacle.

2. **Dynamic Programming with Combinatorics**: 
   - **Precompute Factorials and Inverses**: Precompute factorials and their modular inverses up to a sufficient limit (2000 in this case) to efficiently compute binomial coefficients modulo \(10^9 + 7\).
   - **Handling Obstacles**: Filter out any obstacles that coincide with the start or end positions since these are guaranteed to be free. Sort the remaining obstacles along with the start and end positions in row-major order (by row, then column).
   - **Dynamic Programming Setup**: For each point (including start, obstacles, and end), compute the number of paths from the start to that point without passing through any obstacles. This involves:
     - Calculating the total paths from (1, 1) to the current point using binomial coefficients.
     - Subtracting paths that pass through any preceding obstacle (points processed earlier in the sorted order) multiplied by the paths from that obstacle to the current point.

3. **Result Extraction**: The value computed for the end position (h, w) after processing all points gives the number of valid paths modulo \(10^9 + 7\).

### Solution Code
```python
import sys

mod = 10**9 + 7
max_n = 2000

fact = [1] * (max_n + 1)
inv_fact = [1] * (max_n + 1)

for i in range(1, max_n + 1):
    fact[i] = fact[i - 1] * i % mod

inv_fact[max_n] = pow(fact[max_n], mod - 2, mod)
for i in range(max_n, 0, -1):
    inv_fact[i - 1] = inv_fact[i] * i % mod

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
        if (r, c) == (1, 1) or (r, c) == (h, w):
            continue
        obstacles.append((r, c))
    
    points = [(1, 1)] + obstacles + [(h, w)]
    points.sort(key=lambda x: (x[0], x[1]))
    obstacles_set = set(obstacles)
    
    n = len(points)
    dp = [0] * n
    
    for i in range(n):
        r_i, c_i = points[i]
        total_steps = r_i + c_i - 2
        if total_steps < 0:
            dp[i] = 0
        else:
            if r_i - 1 < 0 or total_steps < (r_i - 1):
                dp[i] = 0
            else:
                dp[i] = fact[total_steps] * inv_fact[r_i - 1] % mod * inv_fact[total_steps - (r_i - 1)] % mod
        
        for j in range(i):
            if points[j] in obstacles_set:
                r_j, c_j = points[j]
                dr = r_i - r_j
                dc = c_i - c_j
                if dr < 0 or dc < 0:
                    continue
                steps_between = dr + dc
                if steps_between < dr or dr < 0:
                    ways_val = 0
                else:
                    ways_val = fact[steps_between] * inv_fact[dr] % mod * inv_fact[steps_between - dr] % mod
                dp[i] = (dp[i] - dp[j] * ways_val) % mod
    
    ans = dp[-1] % mod
    if ans < 0:
        ans += mod
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Precomputation**: Factorials and their modular inverses up to 2000 are precomputed to facilitate efficient binomial coefficient calculations using Fermat's Little Theorem for modular inverses.
2. **Input Handling**: The input is read and parsed. Obstacles coinciding with the start or end positions are filtered out immediately.
3. **Sorting Points**: All relevant points (start, filtered obstacles, end) are sorted in row-major order to process them in a sequence where each point is only reachable from previous points (due to the right/down movement constraint).
4. **Dynamic Programming**:
   - For each point, the total paths from the start to that point (ignoring obstacles) are computed using binomial coefficients.
   - Paths passing through any preceding obstacle are subtracted. The number of paths from an obstacle to the current point is computed using binomial coefficients, and this value is multiplied by the paths to the obstacle (already computed and stored in `dp[j]`).
5. **Result**: The value for the end position after processing all points gives the number of valid paths modulo \(10^9 + 7\), adjusted for any negative results during modulo operations. 

This approach efficiently handles the constraints by leveraging combinatorial mathematics and dynamic programming, ensuring optimal performance even for the upper limits of the problem constraints.