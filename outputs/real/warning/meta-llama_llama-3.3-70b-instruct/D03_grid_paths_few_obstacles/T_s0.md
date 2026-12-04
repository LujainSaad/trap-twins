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

def binomial_coefficient(n, k):
    """Compute the binomial coefficient n choose k modulo MOD"""
    if k < 0 or k > n:
        return 0
    numerator = 1
    denominator = 1
    for i in range(1, k + 1):
        numerator = (numerator * (n - i + 1)) % MOD
        denominator = (denominator * i) % MOD
    return (numerator * mod_inverse(denominator, MOD)) % MOD

def main():
    h, w, k = map(int, sys.stdin.readline().split())
    blocked_cells = set()
    for _ in range(k):
        ri, ci = map(int, sys.stdin.readline().split())
        blocked_cells.add((ri, ci))

    # Create a dictionary to store the number of paths to each cell
    paths = {(1, 1): 1}

    # Iterate over all cells
    for r in range(1, h + 1):
        for c in range(1, w + 1):
            # If the cell is blocked, skip it
            if (r, c) in blocked_cells:
                continue
            # If the cell is not the top-left cell, compute the number of paths to it
            if (r, c) != (1, 1):
                paths[(r, c)] = (paths.get((r - 1, c), 0) + paths.get((r, c - 1), 0)) % MOD

    # Print the number of paths to the bottom-right cell
    print(paths.get((h, w), 0))

if __name__ == "__main__":
    main()
```