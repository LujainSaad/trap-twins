# Try every simple path (no negative cycles, so the best walk is a simple path).
import sys
sys.setrecursionlimit(10000)
data = sys.stdin.read().split()
n, m = int(data[0]), int(data[1])
g = [[] for _ in range(n + 1)]
for i in range(m):
    u, v, w = int(data[2 + 3 * i]), int(data[3 + 3 * i]), int(data[4 + 3 * i])
    g[u].append((v, w))
best = None
seen = [False] * (n + 1)


def dfs(u, d):
    global best
    if u == n:
        best = d if best is None else min(best, d)
        return
    seen[u] = True
    for v, w in g[u]:
        if not seen[v]:
            dfs(v, d + w)
    seen[u] = False


dfs(1, 0)
print(best if best is not None else -1)
