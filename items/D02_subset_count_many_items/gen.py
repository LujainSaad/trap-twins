def _case(rng, n, vmax, S):
    return f"{n} {S}\n{' '.join(str(rng.randint(1, vmax)) for _ in range(n))}\n"


def gen_O(rng):
    n = rng.randint(1, 18)
    vmax = rng.choice([5, 100, 10**9])
    return _case(rng, n, vmax, rng.randint(1, max(1, n * vmax // 2)))


def gen_T(rng):
    if rng.random() < 0.5:
        n = rng.randint(1, 16)
    else:
        n = rng.randint(60, 100)
    vmax = rng.choice([5, 100, 1000])
    return _case(rng, n, vmax, rng.randint(1, min(10**5, max(1, n * vmax // 2))))


def gen_small_T(rng):
    n = rng.randint(1, 10)
    return _case(rng, n, 6, rng.randint(1, 20))


KILLERS_T = ["100 2500\n" + " ".join(str(i % 50 + 1) for i in range(100)) + "\n"]
