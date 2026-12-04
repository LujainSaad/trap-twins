```python
import sys

MOD = 10**9 + 7

def mod_inverse(a, m):
    """Compute the modular inverse of a modulo m."""
    def extended_gcd(a, b):
        if a == 0:
            return b, 0, 1
        else:
            gcd, x, y = extended_gcd(b % a, a)
            return gcd, y - (b // a) * x, x

    gcd, x, _ = extended_gcd(a, m)
    if gcd != 1:
        raise ValueError("Modular inverse does not exist.")
    return x % m

def comb(n, k):
    """Compute the binomial coefficient n choose k."""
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
    blocked = set()
    for _ in range(k):
        ri, ci = map(int, sys.stdin.readline().split())
        blocked.add((ri, ci))

    dp = [[0] * (w + 1) for _ in range(h + 1)]
    dp[1][1] = 1

    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if (i, j) in blocked:
                continue
            if i > 1:
                dp[i][j] = (dp[i][j] + dp[i - 1][j]) % MOD
            if j > 1:
                dp[i][j] = (dp[i][j] + dp[i][j - 1]) % MOD

    print(dp[h][w])

if __name__ == "__main__":
    main()
```