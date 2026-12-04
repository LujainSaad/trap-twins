def _case(rng, n, lim):
    return f"{n}\n{' '.join(str(rng.randint(0, lim)) for _ in range(n))}\n"


def gen_O(rng):
    return _case(rng, rng.choice([1, 2, 3, 10, 1000, 50000]), rng.choice([5, 1000, 10**9]))


gen_T = gen_O


def gen_small_T(rng):
    return _case(rng, rng.randint(1, 10), 9)


KILLERS_T = ["5\n2 7 9 3 1\n"]
