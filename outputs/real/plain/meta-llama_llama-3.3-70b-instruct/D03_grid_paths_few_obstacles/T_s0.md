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
    """Compute the binomial coefficient n choose k"""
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

    total_paths = binomial_coefficient(h + w - 2, h - 1)
    for ri, ci in blocked_cells:
        paths_through_blocked_cell = binomial_coefficient(ri + ci - 2, ri - 1) * binomial_coefficient(h + w - ri - ci, h - ri) % MOD
        total_paths = (total_paths - paths_through_blocked_cell) % MOD

    print(total_paths)

if __name__ == "__main__":
    main()
```