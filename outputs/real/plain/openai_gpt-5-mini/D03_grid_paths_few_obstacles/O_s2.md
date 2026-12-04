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
    blocks = []
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        blocks.append((r, c))
    # include target
    points = sorted(blocks)
    points.append((h, w))
    n = len(points)
    maxN = h + w + 5
    fac = [1] * (maxN)
    for i in range(1, maxN):
        fac[i] = fac[i-1] * i % MOD
    invfac = [1] * (maxN)
    invfac[-1] = pow(fac[-1], MOD-2, MOD)
    for i in range(maxN-2, -1, -1):
        invfac[i] = invfac[i+1] * (i+1) % MOD
    def comb(n, k):
        if k < 0 or k > n or n < 0:
            return 0
        return fac[n] * invfac[k] % MOD * invfac[n-k] % MOD

    dp = [0] * n
    for i, (ri, ci) in enumerate(points):
        # ways from (1,1) to (ri,ci) without considering blocks
        ways = comb((ri-1)+(ci-1), ri-1)
        # subtract paths that go through previous blocked points
        for j in range(i):
            rj, cj = points[j]
            if rj <= ri and cj <= ci:
                down = ri - rj
                right = ci - cj
                ways_through_j = dp[j] * comb(down + right, down) % MOD
                ways = (ways - ways_through_j) % MOD
        dp[i] = ways
    # last point is target (h,w)
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```