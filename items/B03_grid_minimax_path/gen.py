def _grid(rng, h, w, lim):
    rows = [" ".join(str(rng.randint(0, lim)) for _ in range(w)) for _ in range(h)]
    return f"{h} {w}\n" + "\n".join(rows) + "\n"


def gen_O(rng):
    return _grid(rng, rng.randint(1, 60), rng.randint(1, 60), rng.choice([9, 1000, 10**9]))


gen_T = gen_O


def gen_small_T(rng):
    return _grid(rng, rng.randint(1, 5), rng.randint(1, 5), rng.choice([3, 20]))


KILLERS_T = ["3 3\n1 3 1\n1 5 1\n4 2 1\n"]
