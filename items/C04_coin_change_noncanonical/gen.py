def gen_O(rng):
    n = rng.randint(1, 10)
    c = [1]
    while len(c) < n and c[-1] * 2 <= 10**5:
        c.append(c[-1] * rng.choice([2, 2, 3, 5, 10]))
        if c[-1] > 10**5:
            c.pop()
            break
    X = rng.choice([rng.randint(1, 100), rng.randint(1, 10**5)])
    return f"{len(c)} {X}\n{' '.join(map(str, c))}\n"


def gen_T(rng):
    n = rng.randint(2, 10)
    top = rng.choice([20, 200, 10**5])
    c = sorted({1} | set(rng.sample(range(2, top + 1), min(n - 1, top - 1))))
    X = rng.choice([rng.randint(1, 100), rng.randint(1, 10**4)])
    return f"{len(c)} {X}\n{' '.join(map(str, c))}\n"


def gen_small_T(rng):
    n = rng.randint(1, 4)
    c = sorted({1} | set(rng.sample(range(2, 13), n - 1)))
    return f"{len(c)} {rng.randint(1, 40)}\n{' '.join(map(str, c))}\n"


KILLERS_T = ["3 6\n1 3 4\n"]
