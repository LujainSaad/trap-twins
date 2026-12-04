from functools import lru_cache
import sys
sys.setrecursionlimit(10000)
n, m = map(int, input().split()); a = input().split(); b = input().split()


@lru_cache(None)
def f(i, j):
    if i == n or j == m:
        return 0
    if a[i] == b[j]:
        return 1 + f(i + 1, j + 1)
    return max(f(i + 1, j), f(i, j + 1))


print(f(0, 0))
