n, m = map(int, input().split())
g = [[] for _ in range(n + 1)]
for _ in range(m):
    u, v = map(int, input().split())
    g[u].append(v)
reach = []
for s in range(1, n + 1):
    seen = {s}
    st = [s]
    while st:
        u = st.pop()
        for v in g[u]:
            if v not in seen:
                seen.add(v); st.append(v)
    reach.append(seen)
groups = {frozenset(v for v in range(1, n + 1) if v in reach[s - 1] and s in reach[v - 1])
          for s in range(1, n + 1)}
print(len(groups))
