```python
#!/usr/bin/env python3
import sys
sys.setrecursionlimit(1000000)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0]); n = int(data[1]); m = int(data[2])
    if m == 1:
        print(0)
        return
    a %= m

    from functools import lru_cache

    @lru_cache(maxsize=None)
    def geom_sum(k):
        # returns sum_{i=0}^{k-1} a^i mod m
        if k == 0:
            return 0
        if k == 1:
            return 1 % m
        if k % 2 == 0:
            half = geom_sum(k // 2)
            pow_half = pow(a, k // 2, m)
            return (half * (1 + pow_half)) % m
        else:
            return (geom_sum(k - 1) + pow(a, k - 1, m)) % m

    print(geom_sum(n))

if __name__ == "__main__":
    main()
```