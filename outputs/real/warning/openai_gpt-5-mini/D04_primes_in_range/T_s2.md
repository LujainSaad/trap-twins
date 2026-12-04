```python
#!/usr/bin/env python3
import sys
import math

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    L = int(data[0]); R = int(data[1])
    if L > R:
        L, R = R, L

    limit = int(math.isqrt(R))
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[0:2] = b'\x00\x00'  # 0 and 1 not prime if within range
    primes = []
    for i in range(2, limit + 1):
        if sieve[i]:
            primes.append(i)
            step = i
            start = i * i
            if start > limit:
                continue
            sieve[start: limit+1: step] = b'\x00' * (((limit - start)//step) + 1)

    segment_len = R - L + 1
    segment = bytearray(b'\x01') * segment_len

    for p in primes:
        start = (L + p - 1) // p * p
        if start < p * p:
            start = p * p
        if start > R:
            continue
        off = start - L
        step = p
        # mark composites
        segment[off: segment_len: step] = b'\x00' * (((segment_len - 1 - off) // step) + 1)

    if L == 1:
        segment[0] = 0

    print(sum(segment))

if __name__ == "__main__":
    main()
```