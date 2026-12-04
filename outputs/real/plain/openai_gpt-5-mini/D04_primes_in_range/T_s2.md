```python
#!/usr/bin/env python3
import sys
import math

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    L = int(data[0]); R = int(data[1])
    if R < 2 or L > R:
        # if whole range <2 then no primes
        print(0)
        return

    limit = math.isqrt(R) + 1
    # sieve small primes up to limit
    small = bytearray(b'\x01') * (limit + 1)
    if limit >= 0:
        small[0] = 0
    if limit >= 1:
        small[1] = 0
    lim_sqrt = int(math.isqrt(limit))
    for i in range(2, lim_sqrt + 1):
        if small[i]:
            start = i * i
            step = i
            cnt = (limit - start) // step + 1
            small[start:limit+1:step] = b'\x00' * cnt
    primes = [i for i in range(2, limit + 1) if small[i]]

    seg_len = R - L + 1
    seg = bytearray(b'\x01') * seg_len
    # mark numbers < 2 as not prime
    if L == 1:
        seg[0] = 0

    for p in primes:
        p2 = p * p
        start = p2 if p2 >= L else ((L + p - 1) // p) * p
        if start > R:
            continue
        # mark multiples
        off = start - L
        step = p
        # compute count to fill
        cnt = (R - start) // step + 1
        seg[off:seg_len:step] = b'\x00' * cnt

    print(sum(seg))

if __name__ == "__main__":
    main()
```