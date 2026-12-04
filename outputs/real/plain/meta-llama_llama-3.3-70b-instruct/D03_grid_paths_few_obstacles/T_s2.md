```python
import sys
input = sys.stdin.readline

MOD = 10**9 + 7
MAXN = 2 * 10**5 + 5

def mod_inverse(a, m):
    """Modular inverse using Fermat's Little Theorem"""
    return pow(a, m-2, m)

def nCr(n, r, fac, inv):
    """Calculate nCr modulo MOD"""
    return (fac[n] * inv[r] % MOD) * inv[n-r] % MOD

def main():
    h, w, k = map(int, input().split())
    blocked = set()
    for _ in range(k):
        r, c = map(int, input().split())
        blocked.add((r, c))

    fac = [1] * (h + w + 1)
    inv = [1] * (h + w + 1)
    for i in range(1, h + w + 1):
        fac[i] = fac[i-1] * i % MOD
        inv[i] = mod_inverse(fac[i], MOD)

    dp = {}
    def dfs(r, c):
        if (r, c) == (h, w):
            return 1
        if (r, c) in dp:
            return dp[(r, c)]
        if (r, c) in blocked:
            return 0
        res = 0
        if r < h:
            res = (res + dfs(r+1, c)) % MOD
        if c < w:
            res = (res + dfs(r, c+1)) % MOD
        dp[(r, c)] = res
        return res

    print(dfs(1, 1))

if __name__ == "__main__":
    main()
```