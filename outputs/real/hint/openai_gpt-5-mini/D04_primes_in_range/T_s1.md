```python
#!/usr/bin/env python3
import sys
from math import isqrt

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    L = int(data[0]); R = int(data[1])

    # Sieve primes up to sqrt(R)
    limit = isqrt(R) + 1
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[0:2] = b'\x00\x00'  # 0 and 1 not prime
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:limit+1:step] = b'\x00' * (((limit - start) // step) + 1)
    primes = [i for i, val in enumerate(sieve) if val]

    seg_len = R - L + 1
    segment = bytearray(b'\x01') * seg_len  # assume all prime initially

    for p in primes:
        p2 = p * p
        if p2 > R:
            break
        start = p2 if p2 >= L else ((L + p - 1) // p) * p
        # mark multiples of p in [L, R]
        off = start - L
        step = p
        # number of marks: ((R - start) // p) + 1
        count = ((R - start) // step) + 1
        segment[off:seg_len:step] = b'\x00' * count

    if L == 1:
        segment[0] = 0

    # count primes
    result = segment.count(1)
    print(result)

if __name__ == "__main__":
    main()
```