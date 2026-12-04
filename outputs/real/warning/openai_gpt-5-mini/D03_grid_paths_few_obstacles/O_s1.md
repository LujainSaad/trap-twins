```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def modinv(a):
    return pow(a, MOD-2, MOD)

def prepare_factorials(n):
    fact = [1] * (n+1)
    invfact = [1] * (n+1)
    for i in range(1, n+1):
        fact[i] = fact[i-1] * i % MOD
    invfact[n] = modinv(fact[n])
    for i in range(n, 0, -1):
        invfact[i-1] = invfact[i] * i % MOD
    return fact, invfact

def comb(n, k, fact, invfact):
    if k < 0 or k > n or n < 0:
        return 0
    return fact[n] * invfact[k] % MOD * invfact[n-k] % MOD

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it))
    w = int(next(it))
    k = int(next(it))
    blocks = []
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        # ignore start and end if present (problem states they are never blocked)
        # but keep only those within grid
        if 1 <= r <= h and 1 <= c <= w:
            blocks.append((r, c))
    # add target cell
    blocks.append((h, w))
    # sort by row then col
    blocks.sort()
    maxN = h + w + 5
    fact, invfact = prepare_factorials(maxN)
    dp = [0] * len(blocks)
    for i, (ri, ci) in enumerate(blocks):
        # ways from (1,1) to (ri,ci) without considering blocks
        total = comb(ri-1 + ci-1, ri-1, fact, invfact)
        # subtract ways that go through earlier blocks
        for j in range(i):
            rj, cj = blocks[j]
            if rj <= ri and cj <= ci:
                ways_between = comb((ri - rj) + (ci - cj), ri - rj, fact, invfact)
                total = (total - dp[j] * ways_between) % MOD
        dp[i] = total
    # last element corresponds to (h,w)
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```