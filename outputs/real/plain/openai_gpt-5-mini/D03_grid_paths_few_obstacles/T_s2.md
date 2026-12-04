```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def precompute_fact(n, mod=MOD):
    fact = [1] * (n+1)
    invfact = [1] * (n+1)
    for i in range(1, n+1):
        fact[i] = fact[i-1] * i % mod
    invfact[n] = pow(fact[n], mod-2, mod)
    for i in range(n, 0, -1):
        invfact[i-1] = invfact[i] * i % mod
    return fact, invfact

def nCr(n, r, fact, invfact, mod=MOD):
    if r < 0 or r > n or n < 0:
        return 0
    return fact[n] * invfact[r] % mod * invfact[n-r] % mod

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it))
    w = int(next(it))
    k = int(next(it))
    pts = []
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        pts.append((r, c))
    pts.append((h, w))
    pts.sort()  # sorts by r then c
    max_n = h + w + 5
    fact, invfact = precompute_fact(max_n)
    dp = [0] * len(pts)
    for i, (ri, ci) in enumerate(pts):
        total = nCr(ri+ci-2, ri-1, fact, invfact)
        sub = 0
        for j in range(i):
            rj, cj = pts[j]
            if rj <= ri and cj <= ci:
                ways = nCr((ri-rj)+(ci-cj), ri-rj, fact, invfact)
                sub = (sub + dp[j] * ways) % MOD
        dp[i] = (total - sub) % MOD
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```