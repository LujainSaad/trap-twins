def _case(rng, n, q):
    lines = []
    for k in range(q):
        if rng.random() < 0.5 and k < q - 1:
            lines.append(f"1 {rng.randint(1, n)} {rng.randint(-10**9, 10**9)}")
        else:
            l = rng.randint(1, n); r = rng.randint(l, n)
            lines.append(f"2 {l} {r}")
    return f"{n} {q}\n" + "\n".join(lines) + "\n"


def gen_O(rng):
    return _case(rng, rng.choice([1, 5, 1000, 10**5]), rng.choice([1, 5, 100, 20000]))


def gen_T(rng):
    if rng.random() < 0.5:
        return _case(rng, rng.choice([1, 5, 1000]), rng.choice([1, 5, 100, 5000]))
    return _case(rng, rng.randint(10**8, 10**9), rng.choice([5, 100, 20000]))


def gen_small_T(rng):
    return _case(rng, rng.randint(1, 8), rng.randint(1, 8))


KILLERS_T = ["1000000000 3\n1 999999999 5\n1 1 3\n2 1 1000000000\n"]
