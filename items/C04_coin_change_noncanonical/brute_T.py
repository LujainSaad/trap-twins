from functools import lru_cache
n, X = map(int, input().split())
c = list(map(int, input().split()))


@lru_cache(None)
def f(x):
    return 0 if x == 0 else min(f(x - v) + 1 for v in c if v <= x)


print(f(X))
