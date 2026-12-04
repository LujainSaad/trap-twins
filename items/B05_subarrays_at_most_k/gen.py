def _case(rng, n, lim, K):
    return f"{n} {K}\n{' '.join(str(rng.randint(0, lim)) for _ in range(n))}\n"


def gen_O(rng):
    n = rng.choice([1, 5, 50, 3000, 30000])
    lim = rng.choice([1, 5, 100, 10**4])
    return _case(rng, n, lim, rng.randint(0, max(1, lim * rng.choice([1, 3, 20]))))


gen_T = gen_O


def gen_small_T(rng):
    return _case(rng, rng.randint(1, 8), 4, rng.randint(0, 8))


gen_small_O = gen_small_T

KILLERS_T = ["5 3\n1 2 1 0 3\n"]
