def _arr(rng, n, lim):
    return f"{n}\n{' '.join(str(rng.randint(-lim, lim)) for _ in range(n))}\n"


def gen_O(rng):
    return _arr(rng, rng.choice([1, 2, 10, 300, 3000]), rng.choice([5, 1000, 10**9]))


gen_T = gen_O


def gen_small_T(rng):
    return _arr(rng, rng.randint(1, 9), rng.choice([3, 10]))


gen_small_O = gen_small_T

KILLERS_T = ["5\n2 4 1 3 5\n"]
