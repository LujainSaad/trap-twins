```python
#!/usr/bin/env python3
import sys

def sum_powers(a, n, m):
    # returns sum_{i=0}^{n-1} a^i mod m
    if n == 0:
        return 0
    if n == 1:
        return 1 % m
    t = n // 2
    half = sum_powers(a, t, m)
    p = pow(a, t, m)
    if n % 2 == 0:
        return (half * (1 + p)) % m
    else:
        return (half * (1 + p) + pow(a, 2 * t, m)) % m

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    # If modulus is 1 everything is 0
    if m == 1:
        print(0)
        return
    result = sum_powers(a % m, n, m)
    print(result)

if __name__ == "__main__":
    main()
```