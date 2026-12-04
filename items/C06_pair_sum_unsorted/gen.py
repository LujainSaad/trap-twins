def _case(rng, n, lim, srt):
    a = [rng.randint(-lim, lim) for _ in range(n)]
    if srt:
        a.sort()
    if n >= 2 and rng.random() < 0.8:
        i, j = rng.sample(range(n), 2)
        K = a[i] + a[j]
    else:
        K = rng.randint(-2 * lim, 2 * lim)
    return f"{n} {K}\n{' '.join(map(str, a))}\n"


def gen_O(rng):
    return _case(rng, rng.choice([1, 2, 10, 1000, 50000]), rng.choice([5, 1000, 10**9]), True)


def gen_T(rng):
    return _case(rng, rng.choice([1, 2, 10, 1000, 50000]), rng.choice([5, 1000, 10**9]), False)


def gen_small_T(rng):
    return _case(rng, rng.randint(1, 9), 5, False)


def gen_small_O(rng):
    return _case(rng, rng.randint(1, 9), 5, True)


KILLERS_T = ["4 7\n1 6 5 2\n"]
