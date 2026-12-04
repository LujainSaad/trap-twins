```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it)); w = int(next(it)); k = int(next(it))
    obs = []
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        # ignore start/end as they are guaranteed free, but include only valid within grid
        if 1 <= r <= h and 1 <= c <= w:
            obs.append((r, c))
    MOD = 10**9 + 7

    # Precompute factorials up to h+w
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

    # sort obstacles by (r,c)
    obs.sort()
    m = len(obs)
    dp = [0] * m

    for i in range(m):
        ri, ci = obs[i]
        # ways from (1,1) to (ri,ci)
        ways = comb((ri-1)+(ci-1), ri-1)
        # subtract ways that pass through earlier obstacles
        for j in range(i):
            rj, cj = obs[j]
            if rj <= ri and cj <= ci:
                dr = ri - rj
                dc = ci - cj
                ways -= dp[j] * comb(dr+dc, dr) % MOD
        dp[i] = ways % MOD

    # compute ways to destination
    total = comb((h-1)+(w-1), h-1)
    for j in range(m):
        rj, cj = obs[j]
        if rj <= h and cj <= w:
            dr = h - rj
            dc = w - cj
            total -= dp[j] * comb(dr+dc, dr) % MOD
    total %= MOD
    print(total)

if __name__ == "__main__":
    main()
```