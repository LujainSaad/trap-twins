def gen_O(rng):
    return f"{rng.choice([1, 9, 10, 11, 189, 190, rng.randint(1, 10**6)])}\n"


def gen_T(rng):
    if rng.random() < 0.6:
        return f"{rng.randint(1, 10**5)}\n"
    return f"{rng.randint(10**15, 10**18)}\n"


def gen_small_T(rng):
    return f"{rng.randint(1, 3000)}\n"


KILLERS_T = ["1000000000000000000\n", "123456789012345678\n"]


EXTRA_T = ["%d\n" % n for n in range(1, 31)] + ["189\n", "190\n", "191\n", "2889\n", "2890\n"]
