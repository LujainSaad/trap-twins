def gen_O(rng):
    return f"{rng.choice([1, 2, 3, rng.randint(1, 1000), rng.randint(1, 10**6)])}\n"


def gen_T(rng):
    if rng.random() < 0.5:
        R = rng.randint(1, 10**6)
        return f"{rng.randint(1, R)} {R}\n"
    L = rng.randint(10**9, 10**12 - 10**5)
    return f"{L} {L + rng.randint(0, 10**5)}\n"


def gen_small_T(rng):
    L = rng.choice([1, 2, rng.randint(1, 10**6)])
    return f"{L} {L + rng.randint(0, 300)}\n"


KILLERS_T = ["999999000000 1000000000000\n"]


EXTRA_T = ["1 1\n", "1 2\n", "2 2\n", "1 81\n", "4 4\n", "1 100\n", "90 100\n", "999983 999983\n", "1 1000000\n", "999999999989 1000000000000\n"]
