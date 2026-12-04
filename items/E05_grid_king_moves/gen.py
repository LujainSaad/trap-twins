def _grid(rng, h, w, p):
    rows = [["#" if rng.random() < p else "." for _ in range(w)] for _ in range(h)]
    rows[0][0] = "."
    rows[h - 1][w - 1] = "."
    return f"{h} {w}\n" + "\n".join("".join(r) for r in rows) + "\n"


def gen_O(rng):
    return _grid(rng, rng.randint(1, 150), rng.randint(1, 150), rng.choice([0.1, 0.3, 0.45]))


gen_T = gen_O


def gen_small_T(rng):
    return _grid(rng, rng.randint(1, 6), rng.randint(1, 6), rng.choice([0.2, 0.4]))


KILLERS_T = ["3 3\n.#.\n#.#\n.#.\n"]
