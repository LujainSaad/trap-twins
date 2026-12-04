def _case(rng, n, lim):
    return f"{n}\n{' '.join(str(rng.randint(1, lim)) for _ in range(n))}\n"


def gen_O(rng):
    return _case(rng, rng.choice([1, 5, 100, 5000, 50000]), rng.choice([3, 50, 10**9]))


gen_T = gen_O


def gen_small_T(rng):
    return _case(rng, rng.randint(1, 10), rng.choice([3, 6]))


KILLERS_T = ["6\n2 2 3 1 3 3\n"]
