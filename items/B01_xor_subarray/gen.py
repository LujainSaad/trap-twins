# Random input generators. Each function gets a random.Random and returns the input text.

def gen_O(rng):
    n = rng.choice([1, 2, 5, 10, 50, 300, 2000])
    lim = rng.choice([10, 1000, 10**9])
    a = [rng.randint(-lim, lim) for _ in range(n)]
    return f"{n}\n{' '.join(map(str, a))}\n"


def gen_T(rng):
    n = rng.choice([1, 2, 3, 5, 10, 50, 300, 2000])
    bits = rng.choice([3, 8, 30])
    a = [rng.randrange(0, 1 << bits) for _ in range(n)]
    return f"{n}\n{' '.join(map(str, a))}\n"


# Hand-made killer tests for T (the trap solution fails these).
KILLERS_T = [
    "3\n1 2 5\n",
]



def gen_small_T(rng):
    n = rng.randint(1, 9)
    return f"{n}\n{' '.join(str(rng.randrange(16)) for _ in range(n))}\n"
