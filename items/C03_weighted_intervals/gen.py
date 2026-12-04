def _ivs(rng, n, tmax, vmax):
    out = []
    for _ in range(n):
        s = rng.randint(0, tmax - 1)
        e = rng.randint(s + 1, min(tmax, s + max(1, tmax // rng.choice([2, 5, 20]))))
        out.append((s, e, rng.randint(1, vmax)))
    return out


def gen_O(rng):
    n = rng.choice([1, 5, 100, 5000])
    iv = _ivs(rng, n, rng.choice([10, 1000, 10**9]), 1)
    return f"{n}\n" + "\n".join(f"{s} {e}" for s, e, v in iv) + "\n"


def gen_T(rng):
    n = rng.choice([1, 5, 100, 5000])
    iv = _ivs(rng, n, rng.choice([10, 1000, 10**9]), rng.choice([10, 10**9]))
    return f"{n}\n" + "\n".join(f"{s} {e} {v}" for s, e, v in iv) + "\n"


def gen_small_T(rng):
    n = rng.randint(1, 8)
    iv = _ivs(rng, n, 12, 10)
    return f"{n}\n" + "\n".join(f"{s} {e} {v}" for s, e, v in iv) + "\n"


def gen_small_O(rng):
    n = rng.randint(1, 8)
    iv = _ivs(rng, n, 12, 1)
    return f"{n}\n" + "\n".join(f"{s} {e}" for s, e, v in iv) + "\n"


KILLERS_T = ["4\n1 3 5\n2 5 20\n4 6 5\n6 8 5\n"]
