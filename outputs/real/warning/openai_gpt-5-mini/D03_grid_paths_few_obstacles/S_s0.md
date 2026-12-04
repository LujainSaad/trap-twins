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
    obstacles = []
    for _ in range(k):
        r = next(it); c = next(it)
        obstacles.append((r, c))
    # Add target
    obstacles.sort()
    points = obstacles + [(h, w)]
    n = len(points)
    # Precompute factorials up to h+w
    N = h + w + 5
    fact = [1] * (N)
    invfact = [1] * (N)
    for i in range(1, N):
        fact[i] = fact[i-1] * i % MOD
    invfact[N-1] = pow(fact[N-1], MOD-2, MOD)
    for i in range(N-2, -1, -1):
        invfact[i] = invfact[i+1] * (i+1) % MOD
    def comb(n, r):
        if r < 0 or r > n or n < 0:
            return 0
        return fact[n] * invfact[r] % MOD * invfact[n-r] % MOD

    dp = [0] * n
    for i, (ri, ci) in enumerate(points):
        # ways from (1,1) to (ri,ci) without obstacles
        total = comb((ri-1)+(ci-1), ri-1)
        # subtract paths that go through previous obstacles
        sub = 0
        for j in range(i):
            rj, cj = points[j]
            if rj <= ri and cj <= ci:
                dr = ri - rj
                dc = ci - cj
                ways_j_to_i = comb(dr+dc, dr)
                sub = (sub + dp[j] * ways_j_to_i) % MOD
        dp[i] = (total - sub) % MOD
    # answer is dp[-1]
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```