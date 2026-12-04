```python
import sys

MOD = 10**9 + 7

def mod_inverse(a, m):
    """Compute the modular inverse of a modulo m"""
    def extended_gcd(a, b):
        if a == 0:
            return b, 0, 1
        else:
            gcd, x, y = extended_gcd(b % a, a)
            return gcd, y - (b // a) * x, x

    gcd, x, _ = extended_gcd(a, m)
    if gcd != 1:
        raise ValueError("Modular inverse does not exist")
    return x % m

def mod_factorial(n, m):
    """Compute n! modulo m"""
    result = 1
    for i in range(1, n + 1):
        result = (result * i) % m
    return result

def mod_binomial_coefficient(n, k, m):
    """Compute the binomial coefficient n choose k modulo m"""
    numerator = mod_factorial(n, m)
    denominator = (mod_factorial(k, m) * mod_factorial(n - k, m)) % m
    return (numerator * mod_inverse(denominator, m)) % m

def main():
    h, w, k = map(int, sys.stdin.readline().split())
    blocked_cells = set()
    for _ in range(k):
        ri, ci = map(int, sys.stdin.readline().split())
        blocked_cells.add((ri, ci))

    # Compute the number of paths from (1, 1) to each cell
    num_paths = {}
    num_paths[(1, 1)] = 1
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if (i, j) == (1, 1):
                continue
            if (i, j) in blocked_cells:
                num_paths[(i, j)] = 0
            else:
                num_paths[(i, j)] = (num_paths.get((i - 1, j), 0) + num_paths.get((i, j - 1), 0)) % MOD

    # Compute the number of paths from each cell to (h, w)
    num_paths_to_end = {}
    num_paths_to_end[(h, w)] = 1
    for i in range(h, 0, -1):
        for j in range(w, 0, -1):
            if (i, j) == (h, w):
                continue
            if (i, j) in blocked_cells:
                num_paths_to_end[(i, j)] = 0
            else:
                num_paths_to_end[(i, j)] = (num_paths_to_end.get((i + 1, j), 0) + num_paths_to_end.get((i, j + 1), 0)) % MOD

    # Compute the number of paths from (1, 1) to (h, w) avoiding blocked cells
    result = 0
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if (i, j) in blocked_cells:
                continue
            result = (result + num_paths[(i, j)] * num_paths_to_end[(i, j)]) % MOD

    print(result)

if __name__ == "__main__":
    main()
```