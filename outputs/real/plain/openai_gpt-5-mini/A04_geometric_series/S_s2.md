```python
#!/usr/bin/env python3
import sys

def geom_pow_sum(a, n, m):
    # returns (a^n mod m, sum_{i=0}^{n-1} a^i mod m)
    if n == 0:
        return (1 % m, 0)
    if n % 2 == 0:
        p, s = geom_pow_sum(a, n // 2, m)
        p2 = (p * p) % m
        s_tot = (s * (1 + p)) % m
        return (p2, s_tot)
    else:
        p, s = geom_pow_sum(a, n - 1, m)
        p_n = (p * a) % m
        s_n = (s + p) % m
        return (p_n, s_n)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0]); n = int(data[1]); m = int(data[2])
    if m == 1:
        print(0)
        return
    a %= m
    # sum = 1 + a + ... + a^{n-1} mod m
    _, s = geom_pow_sum(a, n, m)
    print(s)

if __name__ == "__main__":
    main()
```