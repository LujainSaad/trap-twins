To solve the problem of counting the number of distinct paths from the top-left corner to the bottom-right corner of a grid with blocked cells, we can utilize combinatorial mathematics and dynamic programming. Given the constraints, we need to ensure our solution is efficient, especially since the grid can be as large as 100,000 by 100,000.

Here's a complete Python program that implements this solution:

```python
MOD = 10**9 + 7

def modinv(a, p):
    return pow(a, p - 2, p)

def precompute_factorials(n, mod):
    fact = [1] * (n + 1)
    for i in range(2, n + 1):
        fact[i] = fact[i - 1] * i % mod
    return fact

def binomial_coefficient(n, k, fact, mod):
    if k > n or k < 0:
        return 0
    return fact[n] * modinv(fact[k], mod) % mod * modinv(fact[n - k], mod) % mod

def count_paths(h, w, blocked):
    # Precompute factorials up to h + w
    fact = precompute_factorials(h + w, MOD)
    
    # Sort blocked cells for processing
    blocked.sort()
    
    # Start with the total paths from (1, 1) to (h, w)
    total_paths = binomial_coefficient(h + w - 2, h - 1, fact, MOD)
    
    # Subtract paths that go through each blocked cell
    blocked_paths = 0
    for r, c in blocked:
        paths_to_blocked = binomial_coefficient(r + c - 2, r - 1, fact, MOD)
        paths_from_blocked_to_end = binomial_coefficient(h + w - r - c, h - r, fact, MOD)
        blocked_paths = (blocked_paths + paths_to_blocked * paths_from_blocked_to_end % MOD) % MOD
    
    # The result is total paths minus blocked paths
    result = (total_paths - blocked_paths + MOD) % MOD
    return result

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w, k = map(int, data[0].split())
    blocked = [tuple(map(int, line.split())) for line in data[1:k + 1]]
    
    result = count_paths(h, w, blocked)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Modular Arithmetic**: We define a constant `MOD` for the modulo operation, which is \(10^9 + 7\).

2. **Modular Inverse**: The `modinv` function computes the modular inverse using Fermat's Little Theorem, which is efficient for prime moduli.

3. **Factorial Precomputation**: The `precompute_factorials` function computes the factorials up to \(h + w\) modulo `MOD`.

4. **Binomial Coefficient**: The `binomial_coefficient` function calculates the binomial coefficient \(C(n, k)\) using precomputed factorials and their inverses.

5. **Path Counting**: The `count_paths` function calculates the total number of paths from the start to the end cell, then subtracts the paths that go through each blocked cell.

6. **Input Handling**: The `main` function reads input, processes it, and calls the path counting function.

### Complexity:
- The time complexity is dominated by the factorial computations and the handling of blocked cells, making it efficient given the constraints. The space complexity is primarily for storing factorials and blocked cells, which is manageable within the limits.