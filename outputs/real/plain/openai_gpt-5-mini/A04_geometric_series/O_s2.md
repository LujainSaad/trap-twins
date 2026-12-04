```python
#!/usr/bin/env python3
import sys
sys.setrecursionlimit(1000000)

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

    # return (S(n) = sum_{k=0}^{n-1} a^k mod m, a^n mod m)
    def geom_pow(n):
        if n == 0:
            return 0, 1 % m
        if n == 1:
            return 1 % m, a % m
        if n % 2 == 0:
            s_half, p_half = geom_pow(n // 2)
            p_n = (p_half * p_half) % m
            s = (s_half * (1 + p_half)) % m
            return s, p_n
        else:
            s_prev, p_prev = geom_pow(n - 1)
            p_n = (p_prev * a) % m
            s = (s_prev + p_prev) % m
            return s, p_n

    s, _ = geom_pow(n)
    print(s)

if __name__ == "__main__":
    main()
```