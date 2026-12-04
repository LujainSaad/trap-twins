def _case(rng, n, lim):
    return f"{n}\n{' '.join(str(rng.randint(-lim, lim)) for _ in range(n))}\n"


def gen_O(rng):
    return _case(rng, rng.choice([1, 2, 10, 1000, 50000]), rng.choice([5, 1000, 10**9]))


gen_T = gen_O


def gen_small_T(rng):
    return _case(rng, rng.randint(1, 8), 6)


KILLERS_T = ["4\n5 -3 -2 5\n"]


EXTRA_T = ["1\n-5\n", "3\n-2 -1 -3\n", "2\n-1 -1\n", "3\n0 0 0\n", "4\n3 -1 -1 3\n", "5\n-1 4 -9 4 -1\n"]
