def gen_O(rng):
    return f"{rng.choice([1, 9, 10, rng.randint(1, 1000), rng.randint(1, 10**6)])}\n"


def gen_T(rng):
    if rng.random() < 0.6:
        return f"{rng.randint(1, 10**5)}\n"
    return f"{rng.randint(10**15, 10**18)}\n"


def gen_small_T(rng):
    return f"{rng.randint(1, 5000)}\n"


KILLERS_T = ["1000000000000000000\n", "987654321987654321\n"]
