# Divide and conquer without division (m need not be prime), O(log n).
import sys
sys.setrecursionlimit(10000)
a, n, m = map(int, input().split())


def g(k):
    # returns (a^0 + ... + a^(k-1) mod m, a^k mod m)
    if k == 0:
        return 0, 1 % m
    if k % 2 == 0:
        s, p = g(k // 2)
        return s * (1 + p) % m, p * p % m
    s, p = g(k - 1)
    return (1 + a * s) % m, p * a % m


print(g(n)[0])
