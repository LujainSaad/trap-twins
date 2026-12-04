```python
#!/usr/bin/env python3
import sys
import math

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    L = int(data[0]); R = int(data[1])
    if L < 1: L = 1

    limit = math.isqrt(R)
    if limit >= 2:
        is_prime_small = bytearray(b'\x01') * (limit + 1)
        is_prime_small[0:2] = b'\x00\x00'
        for i in range(2, math.isqrt(limit) + 1):
            if is_prime_small[i]:
                step = i
                start = i * i
                is_prime_small[start:limit+1:step] = b'\x00' * (((limit - start) // step) + 1)
        primes = [i for i in range(2, limit + 1) if is_prime_small[i]]
    else:
        primes = []

    seg_len = R - L + 1
    segment = bytearray(b'\x01') * seg_len

    for p in primes:
        start = (L + p - 1) // p * p
        if start < p * p:
            start = p * p
        # mark multiples of p in [L, R]
        offset = start - L
        step = p
        segment[offset:seg_len:step] = b'\x00' * (((seg_len - 1 - offset) // step) + 1)

    if L == 1:
        segment[0] = 0

    count = sum(segment)
    sys.stdout.write(str(count) + "\n")

if __name__ == "__main__":
    main()
```