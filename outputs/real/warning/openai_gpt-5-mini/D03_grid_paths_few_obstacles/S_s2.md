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
    # Add goal point
    pts.append((h, w))
    # Sort points by row then column
    pts.sort()
    # Precompute factorials
    N = h + w + 5
    fact = [1] * (N)
    invfact = [1] * (N)
    for i in range(1, N):
        fact[i] = fact[i-1] * i % MOD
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
        r_i, c_i = pts[i]
        # ways from start to this point without considering obstacles
        ways = comb((r_i - 1) + (c_i - 1), r_i - 1)
        # subtract ways that go through earlier obstacles
        for j in range(i):
            r_j, c_j = pts[j]
            if r_j <= r_i and c_j <= c_i:
                dr = r_i - r_j
                dc = c_i - c_j
                ways -= dp[j] * comb(dr + dc, dr) % MOD
        dp[i] = ways % MOD

    # The last point is the goal (h,w)
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```