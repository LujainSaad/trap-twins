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
        print(0)
        return

    limit = math.isqrt(R)
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[0:2] = b'\x00\x00'  # 0 and 1 not prime
    lm = math.isqrt(limit)
    for i in range(2, lm + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start: limit+1: step] = b'\x00' * (((limit - start) // step) + 1)

    base_primes = [i for i in range(2, limit + 1) if sieve[i]]

    seg_len = R - L + 1
    is_prime = bytearray(b'\x01') * seg_len

    for p in base_primes:
        start = p * p
        if start < L:
            start = ((L + p - 1) // p) * p
        for j in range(start, R + 1, p):
            is_prime[j - L] = 0

    if L == 1:
        is_prime[0] = 0

    print(sum(is_prime))

if __name__ == "__main__":
    main()
```