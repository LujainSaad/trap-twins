```python
#!/usr/bin/env python3
import sys

def geom_sum(a, n, m):
    # returns (sum_{i=0..n-1} a^i mod m, a^n mod m)
    if n == 0:
        return 0, 1 % m
    if n % 2 == 0:
        S_half, p_half = geom_sum(a, n // 2, m)
        S = (S_half + (p_half * S_half) % m) % m
        p = (p_half * p_half) % m
        return S, p
    else:
        S_prev, p_prev = geom_sum(a, n - 1, m)
        S = (S_prev + p_prev) % m
        p = (p_prev * (a % m)) % m
        return S, p

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0]); n = int(data[1]); m = int(data[2])
    if m == 1:
        print(0)
        return
    ans, _ = geom_sum(a, n, m)
    print(ans)

if __name__ == "__main__":
    main()
```