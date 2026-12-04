# Segmented sieve: base primes up to sqrt(R), then sieve only [L, R].
from math import isqrt
L, R = map(int, input().split())
r = isqrt(R)
base = bytearray([1]) * (r + 1)
base[0:2] = b"\x00\x00"[: min(2, r + 1)]
for p in range(2, isqrt(r) + 1):
    if base[p]:
        base[p * p::p] = bytes(len(range(p * p, r + 1, p)))
seg = bytearray([1]) * (R - L + 1)
for p in range(2, r + 1):
    if base[p]:
        start = max(p * p, (L + p - 1) // p * p)
        if start <= R:
            seg[start - L::p] = bytes(len(range(start, R + 1, p)))
if L <= 1:
    seg[1 - L] = 0
print(sum(seg))
