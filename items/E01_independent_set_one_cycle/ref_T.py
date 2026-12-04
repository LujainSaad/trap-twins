# Remove the one extra edge (u, v); run tree DP twice: once with u banned, once with v banned.
import sys
data = sys.stdin.buffer.read().split()
n = int(data[0])
wt = [0] + [int(x) for x in data[1:1 + n]]
par = list(range(n + 1))


def find(x):
    while par[x] != x:
        par[x] = par[par[x]]
        x = par[x]
    return x


adj = [[] for _ in range(n + 1)]
extra = None
for i in range(n):
    u, v = int(data[1 + n + 2 * i]), int(data[2 + n + 2 * i])
    a, b = find(u), find(v)
    if a == b:
        extra = (u, v)
    else:
        par[a] = b
        adj[u].append(v)
        adj[v].append(u)
parent = [0] * (n + 1)
seen = [False] * (n + 1)
order = []
stack = [1]
seen[1] = True
while stack:
    u = stack.pop()
    order.append(u)
    for v in adj[u]:
        if not seen[v]:
            seen[v] = True
            parent[v] = u
            stack.append(v)
NEG = float("-inf")


def run(banned):
    inc = [0] * (n + 1)
    exc = [0] * (n + 1)
    for u in reversed(order):
        inc[u] = NEG if u == banned else inc[u] + wt[u]
        p = parent[u]
        if p:
            inc[p] += exc[u]
            exc[p] += max(inc[u], exc[u])
    return max(inc[1], exc[1])


print(max(run(extra[0]), run(extra[1])))
