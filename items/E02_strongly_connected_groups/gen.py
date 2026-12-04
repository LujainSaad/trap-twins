def _case(rng, n, m):
    e = [(rng.randint(1, n), rng.randint(1, n)) for _ in range(m)]
    return f"{n} {m}\n" + "".join(f"{u} {v}\n" for u, v in e)


def gen_O(rng):
    n = rng.choice([1, 5, 100, 5000])
    return _case(rng, n, rng.randint(0, 2 * n))


gen_T = gen_O


def gen_small_T(rng):
    n = rng.randint(1, 8)
    return _case(rng, n, rng.randint(0, 12))


KILLERS_T = ["4 4\n1 2\n2 3\n3 1\n3 4\n"]
