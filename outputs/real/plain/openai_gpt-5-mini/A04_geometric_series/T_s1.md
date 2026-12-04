```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0]); n = int(data[1]); m = int(data[2])
    if m == 1:
        print(0)
        return
    a_mod = a % m

    sys.setrecursionlimit(10000)
    def powsum(n):
        # returns (sum_{i=0..n-1} a^i mod m, a^n mod m)
        if n == 0:
            return (0, 1 % m)
        if n == 1:
            return (1 % m, a_mod % m)
        k = n // 2
        s, ak = powsum(k)
        # sum for 2k: s * (1 + a^k)
        s2 = (s * (1 + ak)) % m
        ak2 = (ak * ak) % m  # a^(2k)
        if n % 2 == 0:
            return (s2, ak2)
        else:
            # for 2k+1: add a^(2k)
            return ((s2 + ak2) % m, (ak2 * a_mod) % m)

    result = powsum(n)[0] % m
    print(result)

if __name__ == "__main__":
    main()
```