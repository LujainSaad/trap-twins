Here's a complete Python program that solves the "Blocked Grid" problem as described. The program uses dynamic programming to count the number of paths from the top-left corner to the bottom-right corner of the grid while avoiding blocked cells.

```python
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
    mod = 10**9 + 7
    fact = precompute_factorials(h + w, mod)
    
    total_paths = binomial_coefficient(h + w - 2, h - 1, fact, mod)
    
    blocked_paths = 0
    for r, c in blocked:
        paths_to_blocked = binomial_coefficient(r + c - 2, r - 1, fact, mod)
        paths_from_blocked_to_end = binomial_coefficient(h + w - r - c, h - r, fact, mod)
        blocked_paths = (blocked_paths + paths_to_blocked * paths_from_blocked_to_end) % mod
    
    result = (total_paths - blocked_paths + mod) % mod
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

1. **Modular Inverse**: The function `modinv` computes the modular inverse using Fermat's Little Theorem, which is useful for calculating binomial coefficients modulo \(10^9 + 7\).

2. **Factorial Precomputation**: The function `precompute_factorials` computes the factorials up to \(h + w\) modulo \(10^9 + 7\).

3. **Binomial Coefficient**: The function `binomial_coefficient` calculates the binomial coefficient \(C(n, k)\) using the precomputed factorials and their modular inverses.

4. **Counting Paths**: The function `count_paths` calculates the total number of paths from the top-left to the bottom-right corner of the grid, subtracting the paths that go through each blocked cell.

5. **Main Function**: The `main` function reads input, processes it, and calls the `count_paths` function to get the result, which is then printed.

### Input and Output:
- The program reads from standard input and expects the first line to contain the dimensions of the grid and the number of blocked cells, followed by the coordinates of the blocked cells.
- It outputs the number of valid paths modulo \(10^9 + 7\). 

This solution efficiently handles the constraints provided, particularly the large grid size, by focusing on the relatively small number of blocked cells.