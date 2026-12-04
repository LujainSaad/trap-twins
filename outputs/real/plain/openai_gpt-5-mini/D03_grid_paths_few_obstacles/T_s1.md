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
    points = []
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        points.append((r, c))
    # append destination
    points.append((h, w))
    # sort by row then col
    points.sort()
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

    m = len(points)
    dp = [0] * m
    for i in range(m):
        ri, ci = points[i]
        # ways from start (1,1) to (ri,ci) without considering obstacles
        total = comb((ri-1) + (ci-1), ri-1)
        # subtract paths that go through earlier blocked points
        s = 0
        for j in range(i):
            rj, cj = points[j]
            if rj <= ri and cj <= ci:
                dx = ri - rj
                dy = ci - cj
                ways_between = comb(dx + dy, dx)
                s = (s + dp[j] * ways_between) % MOD
        dp[i] = (total - s) % MOD
    # last point is destination
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```