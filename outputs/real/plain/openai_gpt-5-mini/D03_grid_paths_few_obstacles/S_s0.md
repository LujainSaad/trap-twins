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
    obstacles = []
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        # Ignore obstacles that are out of bounds (shouldn't happen)
        if 1 <= r <= h and 1 <= c <= w:
            obstacles.append((r, c))
    # Add target
    target = (h, w)
    points = obstacles + [target]
    # Sort by row then column
    points.sort()
    n = len(points)
    # Precompute factorials up to h+w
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

    ways = [0] * n
    for i in range(n):
        ri, ci = points[i]
        # number of ways from (1,1) to (ri,ci) without considering obstacles
        dx = ri - 1
        dy = ci - 1
        ways[i] = comb(dx + dy, dx)
        # subtract paths that go through earlier obstacles
        for j in range(i):
            rj, cj = points[j]
            if rj <= ri and cj <= ci:
                dx2 = ri - rj
                dy2 = ci - cj
                paths_j_to_i = comb(dx2 + dy2, dx2)
                ways[i] = (ways[i] - ways[j] * paths_j_to_i) % MOD

    # The last point is the target
    print(ways[-1] % MOD)

if __name__ == "__main__":
    main()
```