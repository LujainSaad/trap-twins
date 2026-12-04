def _case(rng, n, K, lo, hi):
    return f"{n} {K}\n{' '.join(str(rng.randint(lo, hi)) for _ in range(n))}\n"


def gen_O(rng):
    n = rng.choice([1, 5, 50, 2000, 20000])
    hi = rng.choice([10, 10**5])
    return _case(rng, n, rng.randint(1, max(1, n * hi // rng.choice([1, 3, 20]))), 1, hi)


def gen_T(rng):
    n = rng.choice([1, 5, 50, 2000, 20000])
    hi = rng.choice([10, 10**5])
    return _case(rng, n, rng.randint(1, max(1, n * hi // rng.choice([5, 30, 200]))), -hi, hi)


def gen_small_T(rng):
    return _case(rng, rng.randint(1, 8), rng.randint(1, 12), -6, 6)


KILLERS_T = ["4 5\n1 -5 4 1\n"]
