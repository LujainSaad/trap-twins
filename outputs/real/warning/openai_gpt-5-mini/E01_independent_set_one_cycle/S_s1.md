```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    f = [0] * (n + 1)
    for i in range(1, n+1):
        f[i] = next(it)
    adj = [[] for _ in range(n+1)]
    for _ in range(n-1):
        u = next(it); v = next(it)
        adj[u].append(v)
        adj[v].append(u)

    parent = [0] * (n+1)
    order = []
    stack = [1]
    parent[1] = -1
    while stack:
        u = stack.pop()
        order.append(u)
        for v in adj[u]:
            if v == parent[u]:
                continue
            parent[v] = u
            stack.append(v)

    dp0 = [0] * (n+1)  # u not taken
    dp1 = [0] * (n+1)  # u taken

    for u in reversed(order):
        take = f[u]
        notake = 0
        for v in adj[u]:
            if v == parent[u]:
                continue
            notake += max(dp0[v], dp1[v])
            take += dp0[v]
        dp0[u] = notake
        dp1[u] = take

    print(max(dp0[1], dp1[1]))

if __name__ == "__main__":
    main()
```