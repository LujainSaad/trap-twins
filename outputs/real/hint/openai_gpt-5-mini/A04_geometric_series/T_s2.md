```python
#!/usr/bin/env python3
import sys
sys.setrecursionlimit(10000)

def geom(a, n, m):
    # returns (a^n mod m, sum_{i=0}^{n-1} a^i mod m)
    if n == 0:
        return (1 % m, 0)
    if n % 2 == 0:
        p, s = geom(a, n // 2, m)
        p2 = (p * p) % m
        s2 = (s * (1 + p)) % m
        return (p2, s2)
    else:
        p, s = geom(a, n - 1, m)
        p2 = (p * a) % m
        s2 = (s + p) % m
        return (p2, s2)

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
    a %= m
    _, s = geom(a, n, m)
    print(s % m)

if __name__ == "__main__":
    main()
```