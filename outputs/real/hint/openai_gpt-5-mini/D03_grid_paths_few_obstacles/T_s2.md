```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def prepare_factorials(n, mod):
    fact = [1] * (n+1)
    invfact = [1] * (n+1)
    for i in range(1, n+1):
        fact[i] = fact[i-1] * i % mod
    invfact[n] = pow(fact[n], mod-2, mod)
    for i in range(n, 0, -1):
        invfact[i-1] = invfact[i] * i % mod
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
    h = int(next(it)); w = int(next(it)); k = int(next(it))
    pts = []
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        # ignore if (1,1) or (h,w) but input guarantees they are not blocked
        pts.append((r, c))
    # append the target cell
    pts.append((h, w))
    # sort by row then column
    pts.sort()
    maxN = h + w  # maximum factorial needed
    fact, invfact = prepare_factorials(maxN, MOD)
    m = len(pts)
    dp = [0] * m
    for i, (ri, ci) in enumerate(pts):
        # ways from (1,1) to (ri,ci)
        total = comb((ri-1)+(ci-1), ri-1, fact, invfact)
        # subtract paths that go through earlier blocked cells
        for j in range(i):
            rj, cj = pts[j]
            if rj <= ri and cj <= ci:
                ways_j_to_i = comb((ri-rj)+(ci-cj), ri-rj, fact, invfact)
                total -= dp[j] * ways_j_to_i % MOD
        dp[i] = total % MOD
    # last element is target
    print(dp[-1] % MOD)

if __name__ == "__main__":
    main()
```