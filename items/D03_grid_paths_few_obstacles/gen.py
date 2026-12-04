def _case(rng, h, w, k):
    cells = set()
    while len(cells) < k:
        p = (rng.randint(1, h), rng.randint(1, w))
        if p != (1, 1) and p != (h, w):
            cells.add(p)
    return f"{h} {w} {len(cells)}\n" + "".join(f"{r} {c}\n" for r, c in cells)


def gen_O(rng):
    h, w = rng.randint(1, 200), rng.randint(1, 200)
    return _case(rng, h, w, min(rng.randint(0, 300), h * w - 2) if h * w > 2 else 0)


def gen_T(rng):
    if rng.random() < 0.5:
        h, w = rng.randint(1, 100), rng.randint(1, 100)
    else:
        h, w = rng.randint(5 * 10**4, 10**5), rng.randint(5 * 10**4, 10**5)
    return _case(rng, h, w, min(rng.randint(0, 300), h * w - 2) if h * w > 2 else 0)


def gen_small_T(rng):
    h, w = rng.randint(1, 7), rng.randint(1, 7)
    return _case(rng, h, w, min(rng.randint(0, 8), h * w - 2) if h * w > 2 else 0)


KILLERS_T = ["100000 100000 3\n2 2\n50000 50000\n99999 100000\n"]
