```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def modpow(a, e=MOD-2):
    res = 1
    while e:
        if e & 1:
            res = res * a % MOD
        a = a * a % MOD
        e >>= 1
    return res

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it)); w = int(next(it)); k = int(next(it))
    obs = []
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        obs.append((r, c))
    obs.sort()  # sort by row then col

    maxN = h + w + 5
    fact = [1] * (maxN)
    for i in range(1, maxN):
        fact[i] = fact[i-1] * i % MOD
    invfact = [1] * (maxN)
    invfact[-1] = modpow(fact[-1])
    for i in range(maxN-2, -1, -1):
        invfact[i] = invfact[i+1] * (i+1) % MOD

    def comb(n, r):
        if r < 0 or r > n or n < 0:
            return 0
        return fact[n] * invfact[r] % MOD * invfact[n-r] % MOD

    # dp[i] = number of ways from start to obstacle i avoiding earlier obstacles
    dp = [0] * k
    for i in range(k):
        r, c = obs[i]
        dp[i] = comb((r-1)+(c-1), r-1)
        # subtract ways that go through previous obstacles
        for j in range(i):
            rj, cj = obs[j]
            if rj <= r and cj <= c:
                dr = r - rj
                dc = c - cj
                ways = comb(dr+dc, dr)
                dp[i] = (dp[i] - dp[j] * ways) % MOD

    total = comb((h-1)+(w-1), h-1)
    # subtract ways that go through any obstacle (using dp * ways from obstacle to end)
    for i in range(k):
        r, c = obs[i]
        dr = (h - r)
        dc = (w - c)
        ways = comb(dr+dc, dr)
        total = (total - dp[i] * ways) % MOD

    print(total % MOD)

if __name__ == "__main__":
    main()
```