from functools import lru_cache
import sys
sys.setrecursionlimit(10000)
h, w, k = map(int, input().split())
bl = {tuple(map(int, input().split())) for _ in range(k)}


@lru_cache(None)
def f(r, c):
    if r > h or c > w or (r, c) in bl:
        return 0
    if (r, c) == (h, w):
        return 1
    return f(r + 1, c) + f(r, c + 1)


print(f(1, 1) % (10**9 + 7))
