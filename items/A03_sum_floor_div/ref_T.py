# Symmetry around sqrt(n): O(sqrt n).
from math import isqrt
n = int(input())
r = isqrt(n)
print(2 * sum(n // i for i in range(1, r + 1)) - r * r)
