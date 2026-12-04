```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def main():
    data = sys.stdin.read().strip().split()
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
    # Add destination
    pts.append((h, w))
    # Sort by row then column
    pts.sort()
    # precompute factorials up to h+w
    N = h + w + 5
    fact = [1] * (N)
    for i in range(1, N):
        fact[i] = fact[i-1] * i % MOD
    invfact = [1] * (N)
    invfact[N-1] = pow(fact[N-1], MOD-2, MOD)
    for i in range(N-2, -1, -1):
        invfact[i] = invfact[i+1] * (i+1) % MOD

    def comb(n, k):
        if k < 0 or k > n or n < 0:
            return 0
        return fact[n] * invfact[k] % MOD * invfact[n-k] % MOD

    m = len(pts)
    dp = [0] * m
    for i in range(m):
        ri, ci = pts[i]
        # ways from start (1,1) to (ri,ci)
        dr = ri - 1
        dc = ci - 1
        if dr < 0 or dc < 0:
            total = 0
        else:
            total = comb(dr + dc, dr)
        # subtract paths that go through earlier blocked points
        for j in range(i):
            rj, cj = pts[j]
            if rj <= ri and cj <= ci:
                dr2 = ri - rj
                dc2 = ci - cj
                ways_j_to_i = comb(dr2 + dc2, dr2)
                total = (total - dp[j] * ways_j_to_i) % MOD
        dp[i] = total
    # last point is destination
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```