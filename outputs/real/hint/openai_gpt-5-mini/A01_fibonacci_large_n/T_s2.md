```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def fib_pair(n):
    # returns (F(n), F(n+1)) with F(0)=0, F(1)=1
    if n == 0:
        return (0, 1)
    a, b = fib_pair(n >> 1)
    c = (a * ((2 * b - a) % MOD)) % MOD
    d = (a * a + b * b) % MOD
    if n & 1:
        return (d, (c + d) % MOD)
    else:
        return (c, d)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    # problem defines F(1)=F(2)=1, which matches standard Fibonacci with F(0)=0, F(1)=1
    fn, _ = fib_pair(n)
    print(fn % MOD)

if __name__ == "__main__":
    main()
```