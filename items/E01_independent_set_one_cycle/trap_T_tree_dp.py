# Trap: tree DP over a DFS tree, ignoring the extra edge.
import sys
data = sys.stdin.buffer.read().split()
n = int(data[0])
wt = [0] + [int(x) for x in data[1:1 + n]]
adj = [[] for _ in range(n + 1)]
idx = 1 + n
while idx + 1 < len(data):
    u, v = int(data[idx]), int(data[idx + 1])
    idx += 2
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
inc = [0] * (n + 1)
exc = [0] * (n + 1)
for u in reversed(order):
    inc[u] += wt[u]
    p = parent[u]
    if p:
        inc[p] += exc[u]
        exc[p] += max(inc[u], exc[u])
print(max(inc[1], exc[1]))
