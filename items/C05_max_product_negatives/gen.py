def gen_O(rng):
    n = rng.choice([2, 3, 10, 1000, 50000])
    lim = rng.choice([10, 10**9])
    return f"{n}\n{' '.join(str(rng.randint(0, lim)) for _ in range(n))}\n"


def gen_T(rng):
    n = rng.choice([2, 3, 10, 1000, 50000])
    lim = rng.choice([10, 10**9])
    lo = -lim if rng.random() < 0.8 else 0
    return f"{n}\n{' '.join(str(rng.randint(lo, lim)) for _ in range(n))}\n"


def gen_small_T(rng):
    n = rng.randint(2, 8)
    return f"{n}\n{' '.join(str(rng.randint(-9, 9)) for _ in range(n))}\n"


KILLERS_T = ["4\n-5 -4 1 3\n"]
