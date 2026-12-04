```python
#!/usr/bin/env python3
import sys
sys.setrecursionlimit(10000)

def powsum(a_mod, n, m):
    # returns (S, p) where S = sum_{i=0}^{n-1} a^i mod m, p = a^n mod m
    if n == 0:
        return 0, 1 % m
    if n == 1:
        return 1 % m, a_mod % m
    k = n // 2
    S_k, p_k = powsum(a_mod, k, m)
    p_2k = (p_k * p_k) % m
    S_2k = (S_k * (1 + p_k)) % m
    if n % 2 == 0:
        return S_2k, p_2k
    else:
        S = (S_2k + p_2k) % m
        p = (p_2k * a_mod) % m
        return S, p

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0]); n = int(data[1]); m = int(data[2])
    if m == 1:
        print(0)
        return
    a_mod = a % m
    S, _ = powsum(a_mod, n, m)
    print(S % m)

if __name__ == "__main__":
    main()
```