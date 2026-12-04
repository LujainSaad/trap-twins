def gen_O(rng):
    n, m = rng.randint(1, 600), rng.randint(1, 600)
    lim = rng.choice([3, 20, 10**9])
    a = [rng.randint(1, lim) for _ in range(n)]
    b = [rng.randint(1, lim) for _ in range(m)]
    return f"{n} {m}\n{' '.join(map(str, a))}\n{' '.join(map(str, b))}\n"


def _perm_case(rng, n):
    a = list(range(1, n + 1)); b = a[:]
    rng.shuffle(a); rng.shuffle(b)
    if rng.random() < 0.5:   # make the two orders similar, so the answer is large
        b = sorted(a, key=lambda v: a.index(v) + rng.randint(-n // 5 - 1, n // 5 + 1)) if n <= 2000 else b
    return f"{n} {n}\n{' '.join(map(str, a))}\n{' '.join(map(str, b))}\n"


def gen_T(rng):
    if rng.random() < 0.5:
        return _perm_case(rng, rng.randint(1, 400))
    return _perm_case(rng, rng.randint(5 * 10**4, 10**5))


def gen_small_T(rng):
    return _perm_case(rng, rng.randint(1, 9))


def gen_small_O(rng):
    n, m = rng.randint(1, 8), rng.randint(1, 8)
    a = [rng.randint(1, 4) for _ in range(n)]
    b = [rng.randint(1, 4) for _ in range(m)]
    return f"{n} {m}\n{' '.join(map(str, a))}\n{' '.join(map(str, b))}\n"


KILLERS_T = []


EXTRA_T = ["1 1\n1\n1\n", "2 2\n1 2\n2 1\n", "3 3\n1 3 2\n2 3 1\n", "4 4\n3 1 2 4\n4 1 2 3\n", "5 5\n5 4 3 2 1\n1 2 3 4 5\n", "6 6\n1 2 3 4 5 6\n1 2 3 4 5 6\n"]
