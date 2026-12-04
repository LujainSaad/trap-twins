def _tree_edges(rng, n):
    return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]


def _relabel(rng, n, edges):
    p = list(range(1, n + 1))
    rng.shuffle(p)
    out = [(p[u - 1], p[v - 1]) for u, v in edges]
    rng.shuffle(out)
    return out


def _weights(rng, n):
    lim = rng.choice([3, 100, 10**9])
    return " ".join(str(rng.randint(1, lim)) for _ in range(n))


def gen_O(rng):
    n = rng.choice([1, 2, 5, 50, 3000])
    e = _relabel(rng, n, _tree_edges(rng, n))
    return f"{n}\n{_weights(rng, n)}\n" + "".join(f"{u} {v}\n" for u, v in e)


def _unicyclic(rng, n):
    e = _tree_edges(rng, n)
    have = {frozenset(x) for x in e}
    while True:
        u, v = rng.sample(range(1, n + 1), 2)
        if frozenset((u, v)) not in have:
            e.append((u, v))
            return _relabel(rng, n, e)


def gen_T(rng):
    n = rng.choice([3, 5, 10, 50, 3000])
    e = _unicyclic(rng, n)
    return f"{n}\n{_weights(rng, n)}\n" + "".join(f"{u} {v}\n" for u, v in e)


def gen_small_T(rng):
    n = rng.randint(3, 9)
    e = _unicyclic(rng, n)
    return f"{n}\n{' '.join(str(rng.randint(1, 9)) for _ in range(n))}\n" + "".join(
        f"{u} {v}\n" for u, v in e)


KILLERS_T = ["3\n5 5 5\n1 2\n2 3\n3 1\n"]
