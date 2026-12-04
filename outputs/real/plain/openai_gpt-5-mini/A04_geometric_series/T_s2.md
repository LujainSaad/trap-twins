```python
#!/usr/bin/env python3
import sys

def pow_sum(a_mod, n, m):
    # returns (a_mod^n % m, sum_{i=0}^{n-1} a_mod^i % m)
    if n == 0:
        return (1 % m, 0)
    k = n // 2
    p, s = pow_sum(a_mod, k, m)  # p = a^k % m, s = sum_{i=0}^{k-1} a^i % m
    p2 = (p * p) % m            # a^{2k} % m
    s2 = (s * (1 + p)) % m      # sum for 2k terms
    if n % 2 == 0:
        return (p2, s2)
    else:
        # n = 2k + 1
        # sum = sum_{2k} + a^{2k}
        return ((p2 * a_mod) % m, (s2 + p2) % m)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0]); n = int(data[1]); m = int(data[2])
    if m == 1:
        print(0)
        return
    a_mod = a % m
    _, s = pow_sum(a_mod, n, m)
    print(s)

if __name__ == "__main__":
    main()
```