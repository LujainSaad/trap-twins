```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def fib_pair(n):
    # returns (F(n), F(n+1)) with F(0)=0, F(1)=1
    if n == 0:
        return (0, 1)
    a, b = fib_pair(n >> 1)
    c = a * ((b << 1) - a) % MOD  # F(2k)
    d = (a * a + b * b) % MOD     # F(2k+1)
    if n & 1:
        return (d, (c + d) % MOD)
    else:
        return (c, d)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    # Problem defines F(1)=F(2)=1; using standard F(0)=0 so F(n) is fib_pair(n)[0]
    result = fib_pair(n)[0]
    print(result)

if __name__ == "__main__":
    main()
```