```python
#!/usr/bin/env python3
import sys

def modpow(a, e, m):
    if m == 1:
        return 0
    a %= m
    res = 1 % m
    while e > 0:
        if e & 1:
            res = (res * a) % m
        a = (a * a) % m
        e >>= 1
    return res

def geom_sum(a, n, m):
    # returns sum_{i=0}^{n-1} a^i mod m
    if m == 1:
        return 0
    if n == 0:
        return 0
    if n == 1:
        return 1 % m
    a %= m
    if n % 2 == 0:
        half = geom_sum(a, n // 2, m)
        pow_half = modpow(a, n // 2, m)
        return (half * (1 + pow_half)) % m
    else:
        # odd: S(n) = S(n-1) + a^{n-1}
        return (geom_sum(a, n - 1, m) + modpow(a, n - 1, m)) % m

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    result = geom_sum(a, n, m)
    print(result)

if __name__ == "__main__":
    main()
```