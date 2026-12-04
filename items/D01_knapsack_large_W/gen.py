def _case(rng, n, W, vmax):
    rows = [f"{rng.randint(1, W)} {rng.randint(1, vmax)}" for _ in range(n)]
    return f"{n} {W}\n" + "\n".join(rows) + "\n"


def gen_O(rng):
    return _case(rng, rng.randint(1, 30), rng.choice([5, 100, 3000]), rng.choice([10, 10**9]))


def gen_T(rng):
    n = rng.randint(1, 40)
    if rng.random() < 0.5:
        return _case(rng, n, rng.choice([5, 100, 2000]), rng.choice([10, 300]))
    return _case(rng, n, rng.randint(10**8, 10**9), rng.choice([10, 300]))


def gen_small_T(rng):
    return _case(rng, rng.randint(1, 8), rng.choice([5, 30]), 20)


gen_small_O = gen_small_T

KILLERS_T = ["3 1000000000\n400000000 30\n500000000 50\n600000000 60\n"]
