```python
#!/usr/bin/env python3
import sys
sys.setrecursionlimit(10000)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0]); n = int(data[1]); m = int(data[2])
    if m == 1:
        print(0)
        return
    a %= m

    def sum_pow(a, n):
        # returns (sum_{i=0..n-1} a^i mod m, a^n mod m)
        if n == 0:
            return (0, 1 % m)
        if n % 2 == 0:
            s, p = sum_pow(a, n // 2)
            s2 = (s + (p * s) ) % m  # s * (1 + p)
            p2 = (p * p) % m
            return (s2, p2)
        else:
            s, p = sum_pow(a, n - 1)
            s2 = (s + p) % m
            p2 = (p * a) % m
            return (s2, p2)

    result, _ = sum_pow(a, n)
    print(result % m)

if __name__ == "__main__":
    main()
```