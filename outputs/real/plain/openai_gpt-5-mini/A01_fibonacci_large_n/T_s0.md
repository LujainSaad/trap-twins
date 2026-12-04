```python
#!/usr/bin/env python3
import sys

def fib_mod(n, mod):
    # Fast doubling iterative method.
    # Returns F(n) modulo mod, where F(0)=0, F(1)=1.
    a, b = 0, 1  # F(0), F(1)
    # process bits from most significant to least
    if n == 0:
        return 0
    bits = n.bit_length()
    for i in range(bits - 1, -1, -1):
        # doubling step: from (a,b)=F(k),F(k+1) to F(2k),F(2k+1)
        c = (a * ((b << 1) - a)) % mod  # F(2k) = F(k)*(2*F(k+1) - F(k))
        d = (a * a + b * b) % mod      # F(2k+1) = F(k)^2 + F(k+1)^2
        if (n >> i) & 1:
            # next is odd index: F(2k+1), F(2k+2)
            a, b = d, (c + d) % mod
        else:
            # next is even index: F(2k), F(2k+1)
            a, b = c, d
    return a

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    try:
        n = int(data[0])
    except:
        return
    MOD = 10**9 + 7
    # The problem defines F(1)=F(2)=1; our fib_mod uses F(0)=0,F(1)=1, so we can directly use it.
    print(fib_mod(n, MOD))

if __name__ == "__main__":
    main()
```