```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it)); w = int(next(it)); k = int(next(it))
    pts = []
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        pts.append((r, c))
    pts.append((h, w))
    pts.sort()  # sort by row then column

    maxN = h + w + 5
    fact = [1] * (maxN)
    for i in range(1, maxN):
        fact[i] = fact[i-1] * i % MOD
    invfact = [1] * (maxN)
    invfact[-1] = pow(fact[-1], MOD-2, MOD)
    for i in range(maxN-2, -1, -1):
        invfact[i] = invfact[i+1] * (i+1) % MOD

    def comb(n, r):
        if r < 0 or r > n or n < 0:
            return 0
        return fact[n] * invfact[r] % MOD * invfact[n-r] % MOD

    n = len(pts)
    dp = [0] * n
    for i in range(n):
        ri, ci = pts[i]
        # ways from (1,1) to (ri,ci) without considering blocks
        dp[i] = comb((ri-1)+(ci-1), ri-1)
        for j in range(i):
            rj, cj = pts[j]
            if rj <= ri and cj <= ci:
                ways = comb((ri-rj)+(ci-cj), ri-rj)
                dp[i] = (dp[i] - dp[j] * ways) % MOD

    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```