def _grid(rng, h, w, p):
    rows = ["".join("#" if rng.random() < p else "." for _ in range(w)) for _ in range(h)]
    return f"{h} {w}\n" + "\n".join(rows) + "\n"


def gen_O(rng):
    return _grid(rng, rng.randint(1, 150), rng.randint(1, 150), rng.choice([0.2, 0.4, 0.55]))


gen_T = gen_O


def gen_small_T(rng):
    return _grid(rng, rng.randint(1, 6), rng.randint(1, 6), rng.choice([0.3, 0.5]))


KILLERS_T = ["4 5\n##..#\n#...#\n.....\n#.##.\n"]
