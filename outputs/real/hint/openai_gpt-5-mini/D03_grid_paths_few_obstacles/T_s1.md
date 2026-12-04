```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    h = next(it)
    w = next(it)
    k = next(it)
    pts = []
    for _ in range(k):
        r = next(it); c = next(it)
        # only keep if within bounds (should be), but store
        pts.append((r, c))
    # Add destination
    pts.append((h, w))
    # Sort by row then col
    pts.sort()
    # Precompute factorials up to h+w
    nmax = h + w + 5
    fact = [1] * (nmax)
    for i in range(1, nmax):
        fact[i] = fact[i-1] * i % MOD
    invfact = [1] * (nmax)
    invfact[nmax-1] = pow(fact[nmax-1], MOD-2, MOD)
    for i in range(nmax-2, -1, -1):
        invfact[i] = invfact[i+1] * (i+1) % MOD

    def comb(n, r):
        if r < 0 or r > n or n < 0:
            return 0
        return fact[n] * invfact[r] % MOD * invfact[n-r] % MOD

    m = len(pts)
    dp = [0] * m
    for i in range(m):
        ri, ci = pts[i]
        # ways from start to (ri,ci) without considering blocks
        ways = comb(ri + ci - 2, ri - 1)
        # subtract ways that go through previous blocked points
        for j in range(i):
            rj, cj = pts[j]
            if rj <= ri and cj <= ci:
                dr = ri - rj
                dc = ci - cj
                ways -= dp[j] * comb(dr + dc, dr)
                ways %= MOD
        dp[i] = ways
    # The last point is (h,w)
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```