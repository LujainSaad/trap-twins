```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def fib_pair(n):
    # returns (F(n), F(n+1)) with F(0)=0, F(1)=1
    if n == 0:
        return (0, 1)
    a, b = fib_pair(n >> 1)
    c = (a * ((b << 1) - a)) % MOD  # F(2k) = F(k) * (2*F(k+1) - F(k))
    d = (a * a + b * b) % MOD      # F(2k+1) = F(k)^2 + F(k+1)^2
    if n & 1:
        return (d, (c + d) % MOD)
    else:
        return (c, d)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    # input constraints guarantee n >= 1, but fib_pair handles n=0 too
    fn, _ = fib_pair(n)
    print(fn % MOD)

if __name__ == "__main__":
    main()
```