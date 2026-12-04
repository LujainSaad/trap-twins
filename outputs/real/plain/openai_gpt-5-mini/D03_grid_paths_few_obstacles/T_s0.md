```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    it = iter(data)
    h = next(it)
    w = next(it)
    k = next(it)
    blocks = []
    for _ in range(k):
        r = next(it); c = next(it)
        blocks.append((r, c))
    # sort blocked cells
    blocks.sort()
    # points: blocked cells then target
    points = blocks + [(h, w)]
    npoints = len(points)
    # Precompute factorials up to h+w
    maxN = h + w + 5
    fact = [1] * (maxN)
    for i in range(1, maxN):
        fact[i] = fact[i-1] * i % MOD
    invfact = [1] * (maxN)
    invfact[-1] = pow(fact[-1], MOD-2, MOD)
    for i in range(maxN-2, -1, -1):
        invfact[i] = invfact[i+1] * (i+1) % MOD
    def comb(n, k):
        if k < 0 or k > n or n < 0:
            return 0
        return fact[n] * invfact[k] % MOD * invfact[n-k] % MOD

    def ways(a, b):
        # a and b are (r,c), number of paths from a to b moving down/right
        ra, ca = a
        rb, cb = b
        dr = rb - ra
        dc = cb - ca
        if dr < 0 or dc < 0:
            return 0
        return comb(dr+dc, dr)

    dp = [0] * npoints
    for i in range(npoints):
        pi = points[i]
        # ways from start (1,1) to pi
        base = ways((1,1), pi)
        val = base
        for j in range(i):
            pj = points[j]
            wj = ways(pj, pi)
            if wj:
                val -= dp[j] * wj
        dp[i] = val % MOD
    # answer is dp of last point (h,w)
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```