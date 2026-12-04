```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    h = next(it); w = next(it); k = next(it)
    blocks = []
    for _ in range(k):
        r = next(it); c = next(it)
        blocks.append((r, c))
    # sort points by row then col
    blocks.sort()
    # precompute factorials up to h+w
    N = h + w + 5
    fact = [1] * (N)
    for i in range(1, N):
        fact[i] = fact[i-1] * i % MOD
    invfact = [1] * (N)
    invfact[N-1] = pow(fact[N-1], MOD-2, MOD)
    for i in range(N-2, -1, -1):
        invfact[i] = invfact[i+1] * (i+1) % MOD
    def comb(n, r):
        if r < 0 or r > n or n < 0:
            return 0
        return fact[n] * invfact[r] % MOD * invfact[n-r] % MOD

    def paths(a, b):
        (r1, c1) = a
        (r2, c2) = b
        dr = r2 - r1
        dc = c2 - c1
        if dr < 0 or dc < 0:
            return 0
        return comb(dr + dc, dr)

    # dp for blocks: ways to reach each block avoiding earlier blocks
    dp = [0] * k
    start = (1, 1)
    end = (h, w)
    for i in range(k):
        p = blocks[i]
        total = paths(start, p)
        s = 0
        for j in range(i):
            q = blocks[j]
            if q[0] <= p[0] and q[1] <= p[1]:
                s = (s + dp[j] * paths(q, p)) % MOD
        dp[i] = (total - s) % MOD

    total_all = paths(start, end)
    subtract = 0
    for i in range(k):
        p = blocks[i]
        subtract = (subtract + dp[i] * paths(p, end)) % MOD
    ans = (total_all - subtract) % MOD
    print(ans)

if __name__ == "__main__":
    main()
```