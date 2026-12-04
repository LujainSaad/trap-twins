```python
#!/usr/bin/env python3
import sys

def geo_pow_sum(a, n, m):
    # returns (a^n % m, sum_{i=0..n-1} a^i % m)
    if n == 0:
        return (1 % m, 0)
    if n % 2 == 0:
        p, s = geo_pow_sum(a, n // 2, m)
        p2 = (p * p) % m
        s2 = (s * (1 + p)) % m
        return (p2, s2)
    else:
        p_prev, s_prev = geo_pow_sum(a, n - 1, m)
        s_new = (s_prev + p_prev) % m
        p_new = (p_prev * a) % m
        return (p_new, s_new)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    if m == 1:
        print(0)
        return
    a_mod = a % m
    _, s = geo_pow_sum(a_mod, n, m)
    print(s % m)

if __name__ == "__main__":
    main()
```