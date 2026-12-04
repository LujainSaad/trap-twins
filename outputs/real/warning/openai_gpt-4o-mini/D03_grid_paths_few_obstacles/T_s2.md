To solve the problem of counting the number of distinct paths from the top-left corner to the bottom-right corner of a grid while avoiding blocked cells, we can use dynamic programming combined with combinatorial mathematics. Here's a step-by-step breakdown of the approach:

1. **Dynamic Programming Table**: We'll maintain a DP table where `dp[i][j]` represents the number of ways to reach cell `(i, j)` from `(1, 1)`.

2. **Combinatorial Paths**: The number of ways to reach a cell `(i, j)` from `(1, 1)` without any blocks can be calculated using combinatorial mathematics. The number of paths to reach `(i, j)` is given by the binomial coefficient:
   \[
   C(i+j-2, i-1) = \frac{(i+j-2)!}{(i-1)!(j-1)!}
   \]
   This represents choosing `i-1` down moves from a total of `i+j-2` moves.

3. **Handling Blocked Cells**: For each blocked cell, we need to subtract the paths that go through that cell. If a cell `(r, c)` is blocked, the number of paths to it can be calculated and then subtracted from the paths to cells that can reach `(r, c)`.

4. **Modular Arithmetic**: Since the numbers can get very large, all calculations will be done modulo \(10^9 + 7\).

5. **Precomputation**: We will precompute factorials and their modular inverses up to the maximum possible value of `h + w` to efficiently compute the binomial coefficients.

Here's the complete Python program implementing the above logic:

```python
MOD = 10**9 + 7

def mod_inv(x, p):
    return pow(x, p - 2, p)

def precompute_factorials(n):
    fact = [1] * (n + 1)
    for i in range(2, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    inv_fact[n] = mod_inv(fact[n], MOD)
    for i in range(n - 1, 0, -1):
        inv_fact[i] = inv_fact[i + 1] * (i + 1) % MOD
    return fact, inv_fact

def binomial_coefficient(n, k, fact, inv_fact):
    if k < 0 or k > n:
        return 0
    return fact[n] * inv_fact[k] % MOD * inv_fact[n - k] % MOD

def count_paths(h, w, blocked):
    max_factorial = h + w
    fact, inv_fact = precompute_factorials(max_factorial)
    
    # Sort blocked cells
    blocked.sort()
    
    # Total paths to (h, w) without blocks
    total_paths = binomial_coefficient(h + w - 2, h - 1, fact, inv_fact)
    
    # Subtract paths through each blocked cell
    blocked_paths = 0
    for r, c in blocked:
        paths_to_blocked = binomial_coefficient(r + c - 2, r - 1, fact, inv_fact)
        paths_from_blocked_to_end = binomial_coefficient(h + w - r - c, h - r, fact, inv_fact)
        blocked_paths = (blocked_paths + paths_to_blocked * paths_from_blocked_to_end % MOD) % MOD
    
    result = (total_paths - blocked_paths + MOD) % MOD
    return result

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

h, w, k = map(int, data[0].split())
blocked = [tuple(map(int, line.split())) for line in data[1:k + 1]]

# Calculate and print the result
print(count_paths(h, w, blocked))
```

### Explanation of the Code:
- **Input Handling**: We read the grid dimensions and blocked cells.
- **Factorial Precomputation**: We compute factorials and their inverses for efficient binomial coefficient calculations.
- **Path Counting**: We calculate the total paths to the destination and subtract paths that go through each blocked cell.
- **Output**: Finally, we print the result, ensuring it's non-negative by using modulo arithmetic. 

This approach efficiently handles the constraints and provides the correct count of paths while avoiding blocked cells.