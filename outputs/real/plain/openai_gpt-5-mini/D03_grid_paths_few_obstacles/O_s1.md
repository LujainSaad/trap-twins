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
    blocks = []
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        blocks.append((r,c))
    # include destination
    blocks.append((h,w))
    # sort by row then col
    blocks.sort()
    # precompute factorials up to h+w
    maxn = h + w + 5
    fact = [1] * (maxn)
    for i in range(1, maxn):
        fact[i] = fact[i-1] * i % MOD
    invfact = [1] * (maxn)
    invfact[-1] = pow(fact[-1], MOD-2, MOD)
    for i in range(maxn-2, -1, -1):
        invfact[i] = invfact[i+1] * (i+1) % MOD

    def comb(n, r):
        if r < 0 or r > n or n < 0:
            return 0
        return fact[n] * invfact[r] % MOD * invfact[n-r] % MOD

    dp = [0] * len(blocks)
    for i, (ri, ci) in enumerate(blocks):
        # ways from (1,1) to (ri,ci) without obstacles:
        total_steps = (ri - 1) + (ci - 1)
        ways = comb(total_steps, ri - 1)
        # subtract paths that go through earlier blocks
        for j in range(i):
            rj, cj = blocks[j]
            if rj <= ri and cj <= ci:
                down = ri - rj
                right = ci - cj
                ways_sub = comb(down + right, down)
                ways = (ways - dp[j] * ways_sub) % MOD
        dp[i] = ways
    # last element is target
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```