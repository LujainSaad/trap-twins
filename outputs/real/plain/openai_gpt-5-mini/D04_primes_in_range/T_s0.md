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
        print(0)
        return

    limit = math.isqrt(R)
    if limit < 2:
        primes = []
    else:
        is_small = bytearray(b'\x01') * (limit + 1)
        is_small[0:2] = b'\x00\x00' if limit >= 1 else b'\x00'
        lim_sqrt = math.isqrt(limit)
        for i in range(2, lim_sqrt + 1):
            if is_small[i]:
                start = i * i
                step = i
                is_small[start:limit+1:step] = b'\x00' * (((limit - start) // step) + 1)
        primes = [i for i in range(2, limit + 1) if is_small[i]]

    seg_len = R - L + 1
    segment = bytearray(b'\x01') * seg_len

    for p in primes:
        start = p * p
        if start < L:
            start = ((L + p - 1) // p) * p
        # mark multiples of p in [L, R]
        for m in range(start, R + 1, p):
            segment[m - L] = 0

    if L == 1:
        segment[0] = 0

    print(segment.count(1))

if __name__ == "__main__":
    main()
```