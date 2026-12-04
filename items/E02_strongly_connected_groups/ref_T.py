# Kosaraju's algorithm, iterative.
import sys
data = sys.stdin.buffer.read().split()
n, m = int(data[0]), int(data[1])
g = [[] for _ in range(n + 1)]
rg = [[] for _ in range(n + 1)]
for i in range(m):
    u, v = int(data[2 + 2 * i]), int(data[3 + 2 * i])
    g[u].append(v)
    rg[v].append(u)
seen = [False] * (n + 1)
order = []
for s in range(1, n + 1):
    if seen[s]:
        continue
    seen[s] = True
    stack = [(s, 0)]
    while stack:
        u, i = stack.pop()
        if i < len(g[u]):
            stack.append((u, i + 1))
            v = g[u][i]
            if not seen[v]:
                seen[v] = True
                stack.append((v, 0))
        else:
            order.append(u)
comp = [0] * (n + 1)
groups = 0
for s in reversed(order):
    if comp[s]:
        continue
    groups += 1
    comp[s] = groups
    stack = [s]
    while stack:
        u = stack.pop()
        for v in rg[u]:
            if not comp[v]:
                comp[v] = groups
                stack.append(v)
print(groups)
