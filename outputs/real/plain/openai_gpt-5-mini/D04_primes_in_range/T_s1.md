```python
#!/usr/bin/env python3
import sys
import math

def primes_upto(n):
    if n < 2:
        return []
    sieve = bytearray(b'\x01') * (n + 1)
    sieve[0:2] = b'\x00\x00'
    lim = math.isqrt(n)
    for i in range(2, lim + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:n+1:step] = b'\x00' * (((n - start) // step) + 1)
    return [i for i, v in enumerate(sieve) if v]

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    L = int(data[0]); R = int(data[1])
    if R < 2 or L > R:
        print(0)
        return

    limit = math.isqrt(R)
    small_primes = primes_upto(limit)

    seg_len = R - L + 1
    seg = bytearray(b'\x01') * seg_len

    for p in small_primes:
        start = p * p
        if start < L:
            start = ((L + p - 1) // p) * p
        for multiple in range(start, R + 1, p):
            seg[multiple - L] = 0

    if L == 1:
        seg[0] = 0

    print(sum(seg))

if __name__ == "__main__":
    main()
```