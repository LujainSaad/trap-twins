```python
#!/usr/bin/env python3
import sys
sys.setrecursionlimit(10000)

def geom_sum(a, n, m):
    # returns sum_{i=0..n-1} a^i mod m
    if n == 0:
        return 0
    if n == 1:
        return 1 % m
    if n % 2 == 0:
        half = geom_sum(a, n // 2, m)
        pow_half = pow(a, n // 2, m)
        return (half * (1 + pow_half)) % m
    else:
        return (geom_sum(a, n - 1, m) + pow(a, n - 1, m)) % m

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    # handle trivial m == 1
    if m == 1:
        print(0)
        return
    result = geom_sum(a % m, n, m)
    print(result)

if __name__ == "__main__":
    main()
```