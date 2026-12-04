```python
#!/usr/bin/env python3
import sys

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
    MOD = 10**9 + 7

    # add target
    pts.append((h, w))
    # sort by row then col
    pts.sort()

    # Precompute factorials up to h+w
    maxN = h + w + 5
    fact = [1] * (maxN)
    invfact = [1] * (maxN)
    for i in range(1, maxN):
        fact[i] = fact[i-1] * i % MOD
    invfact[-1] = pow(fact[-1], MOD-2, MOD)
    for i in range(maxN-2, -1, -1):
        invfact[i] = invfact[i+1] * (i+1) % MOD

    def comb(n, k):
        if k < 0 or k > n or n < 0:
            return 0
        return fact[n] * invfact[k] % MOD * invfact[n-k] % MOD

    dp = [0] * len(pts)
    for i, (ri, ci) in enumerate(pts):
        # ways from (1,1) to (ri,ci) without restrictions
        ways = comb((ri-1)+(ci-1), ri-1)
        # subtract paths that go through preceding blocked points
        for j in range(i):
            rj, cj = pts[j]
            if rj <= ri and cj <= ci:
                dr = ri - rj
                dc = ci - cj
                ways -= dp[j] * comb(dr+dc, dr) % MOD
        dp[i] = ways % MOD

    # last point is target
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```