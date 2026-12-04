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
        # ignore if start or end (problem says they are never blocked)
        pts.append((r, c))
    # append destination
    pts.append((h, w))
    # sort by row then column
    pts.sort()
    # precompute factorials up to h+w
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

    dp = []
    for i, (ri, ci) in enumerate(pts):
        ways = comb(ri-1 + ci-1, ri-1)
        # subtract paths that go through previous blocked points
        for j, (rj, cj) in enumerate(pts[:i]):
            if rj <= ri and cj <= ci:
                down = ri - rj
                right = ci - cj
                ways -= dp[j] * comb(down + right, down)
                ways %= MOD
        dp.append(ways % MOD)
    # last element corresponds to destination
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```