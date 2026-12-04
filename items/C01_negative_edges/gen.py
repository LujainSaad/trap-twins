# Random input generators. Each function gets a random.Random and returns the input text.

def _graph(rng, n, m, wmin, wmax, dag):
    edges = []
    # A chain 1 -> ... -> n so that n is always reachable.
    order = [1] + rng.sample(range(2, n), n - 2) + [n] if n > 2 else [1, n]
    pos = {v: i for i, v in enumerate(order)}
    chain_len = rng.randint(1, min(n - 1, 6))
    picks = sorted(rng.sample(range(1, n - 1), chain_len - 1)) if chain_len > 1 else []
    path = [order[0]] + [order[i] for i in picks] + [order[-1]]
    for a, b in zip(path, path[1:]):
        edges.append((a, b, rng.randint(max(wmin, 0), wmax)))
    while len(edges) < m:
        u, v = rng.sample(range(1, n + 1), 2)
        if dag and pos[u] > pos[v]:
            u, v = v, u
        edges.append((u, v, rng.randint(wmin, wmax)))
    rng.shuffle(edges)
    lines = [f"{n} {len(edges)}"] + [f"{u} {v} {w}" for u, v, w in edges]
    return "\n".join(lines) + "\n"


def gen_O(rng):
    n = rng.choice([2, 4, 8, 30, 200, 2000])
    m = rng.randint(n - 1, min(5000, n * 3))
    wmax = rng.choice([10, 1000, 10**9])
    return _graph(rng, n, m, 0, wmax, dag=False)


def gen_T(rng):
    # Edges only go "forward" in a hidden order, so the graph has no cycles at all,
    # which guarantees there is no negative cycle.
    n = rng.choice([4, 6, 8, 30, 100, 300])
    m = rng.randint(n - 1, min(5000, n * 3))
    wmax = rng.choice([10, 1000, 10**9])
    return _graph(rng, n, m, -wmax, wmax, dag=True)


# Hand-made killer tests for T (the trap solution fails these).
KILLERS_T = [
    "4 4\n1 2 2\n1 3 5\n3 2 -4\n2 4 1\n",
]



def gen_small_T(rng):
    n = rng.randint(2, 6)
    return _graph(rng, n, rng.randint(n - 1, 10), -10, 10, dag=True)
