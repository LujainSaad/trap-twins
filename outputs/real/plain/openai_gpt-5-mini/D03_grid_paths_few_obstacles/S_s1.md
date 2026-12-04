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
    obs = []
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        # skip start or goal if they were given (problem says they are free though)
        if (r, c) == (1, 1) or (r, c) == (h, w):
            continue
        obs.append((r, c))
    # Append target as the last point to compute ways to it
    obs.sort()
    obs.append((h, w))
    # Precompute factorials up to (h+w)
    N = h + w + 5
    fact = [1] * (N)
    for i in range(1, N):
        fact[i] = fact[i-1] * i % MOD
    invfact = [1] * (N)
    invfact[-1] = pow(fact[-1], MOD-2, MOD)
    for i in range(N-2, -1, -1):
        invfact[i] = invfact[i+1] * (i+1) % MOD

    def comb(n, k):
        if n < 0 or k < 0 or k > n:
            return 0
        return fact[n] * invfact[k] % MOD * invfact[n-k] % MOD

    m = len(obs)
    dp = [0] * m
    for i in range(m):
        ri, ci = obs[i]
        # total ways from (1,1) to (ri,ci)
        total = comb((ri-1)+(ci-1), ri-1)
        # subtract ways that pass through earlier obstacles
        s = 0
        for j in range(i):
            rj, cj = obs[j]
            if rj <= ri and cj <= ci:
                ways_between = comb((ri-rj)+(ci-cj), ri-rj)
                s = (s + dp[j] * ways_between) % MOD
        dp[i] = (total - s) % MOD

    # answer is dp for target (last element)
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```