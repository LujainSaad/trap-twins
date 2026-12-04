def _case(rng, n, k, lim):
    return f"{n} {k}\n{' '.join(str(rng.randint(1, lim)) for _ in range(n))}\n"


def gen_O(rng):
    k = rng.choice([1, 2, 7, 12, 360, 720720, rng.randint(1, 10**9)])
    return _case(rng, rng.choice([1, 2, 10, 500, 5000]), k, rng.choice([50, 10**6, 10**9]))


gen_T = gen_O


def gen_small_T(rng):
    return _case(rng, rng.randint(1, 9), rng.choice([1, 2, 4, 6, 12]), 30)


gen_small_O = gen_small_T

KILLERS_T = ["5 4\n2 6 3 4 5\n"]
