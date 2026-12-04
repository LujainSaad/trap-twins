L, R = map(int, input().split())


def prime(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d += 1
    return True


print(sum(prime(x) for x in range(L, R + 1)))
