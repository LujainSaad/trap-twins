```python
#!/usr/bin/env python3
import sys
sys.setrecursionlimit(10000)

def sum_pow(a, n, m):
    # returns (S, p) where S = sum_{i=0}^{n-1} a^i mod m, p = a^n mod m
    if n == 0:
        return (0 % m, 1 % m)
    if n % 2 == 0:
        S_k, p_k = sum_pow(a, n // 2, m)
        p = (p_k * p_k) % m
        S = (S_k * ((1 + p_k) % m)) % m
        return (S, p)
    else:
        k = n // 2
        S_k, p_k = sum_pow(a, k, m)
        S_even = (S_k * ((1 + p_k) % m)) % m  # sum for 2*k
        p_k2 = (p_k * p_k) % m               # a^(2*k)
        S = (S_even + p_k2) % m              # add a^(2*k) to get 2*k+1 terms
        p = (p_k2 * a) % m                   # a^(2*k+1)
        return (S, p)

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
    S, _ = sum_pow(a_mod, n, m)
    print(S % m)

if __name__ == "__main__":
    main()
```