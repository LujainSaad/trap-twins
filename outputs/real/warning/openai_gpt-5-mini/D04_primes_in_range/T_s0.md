```python
#!/usr/bin/env python3
import sys
import math

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    L = int(data[0]); R = int(data[1])
    if L < 1:
        L = 1

    sqrtR = math.isqrt(R)
    # Sieve primes up to sqrtR
    primes = []
    if sqrtR >= 2:
        sieve = bytearray(b'\x01') * (sqrtR + 1)
        sieve[0] = 0
        sieve[1] = 0
        upper = math.isqrt(sqrtR)
        for i in range(2, upper + 1):
            if sieve[i]:
                step = i
                start = i * i
                sieve[start: sqrtR+1: step] = b'\x00' * (((sqrtR - start)//step) + 1)
        primes = [i for i in range(2, sqrtR + 1) if sieve[i]]

    # Segmented sieve for [L, R]
    n = R - L + 1
    segment = bytearray(b'\x01') * n

    for p in primes:
        start = p * p
        if start < L:
            start = ((L + p - 1) // p) * p
        # mark multiples
        for m in range(start, R + 1, p):
            segment[m - L] = 0

    # 1 is not prime
    if L == 1:
        segment[0] = 0

    print(sum(segment))

if __name__ == "__main__":
    main()
```