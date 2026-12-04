def _line(rng, n):
    a = rng.choice([0, 1, 2, rng.randint(0, 10**9)])
    m = rng.choice([1, 2, 10**9, rng.randint(1, 10**9), 2**29])
    return f"{a} {n} {m}\n"


def gen_O(rng):
    return _line(rng, rng.choice([1, 2, rng.randint(1, 1000), rng.randint(1, 10**6)]))


def gen_T(rng):
    if rng.random() < 0.6:
        return _line(rng, rng.randint(1, 10**5))
    return _line(rng, rng.randint(10**15, 10**18))


def gen_small_T(rng):
    return f"{rng.randint(0, 20)} {rng.randint(1, 60)} {rng.randint(1, 1000)}\n"


KILLERS_T = ["3 1000000000000000000 1000000000\n", "999999937 123456789012345678 999999000\n"]
