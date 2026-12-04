```python
#!/usr/bin/env python3
import sys

def sum_powers(a, n, m):
    # returns sum_{i=0..n-1} a^i mod m
    if m == 1:
        return 0
    if n == 0:
        return 0
    if n == 1:
        return 1 % m
    if n % 2 == 0:
        half = sum_powers(a, n // 2, m)
        t = pow(a, n // 2, m)
        return (half * (1 + t)) % m
    else:
        return (sum_powers(a, n - 1, m) + pow(a, n - 1, m)) % m

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0]); n = int(data[1]); m = int(data[2])
    print(sum_powers(a % m, n, m))

if __name__ == "__main__":
    main()
```