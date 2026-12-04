```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    w = [0] * (n + 1)
    for i in range(1, n + 1):
        w[i] = next(it)
    adj = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        u = next(it); v = next(it)
        adj[u].append(v)
        adj[v].append(u)

    parent = [0] * (n + 1)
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

    dp0 = [0] * (n + 1)  # not taken
    dp1 = [0] * (n + 1)  # taken

    for u in reversed(order):
        take = w[u]
        not_take = 0
        for v in adj[u]:
            if v == parent[u]:
                continue
            not_take += max(dp0[v], dp1[v])
            take += dp0[v]
        dp0[u] = not_take
        dp1[u] = take

    res = max(dp0[1], dp1[1])
    print(res)

if __name__ == "__main__":
    main()
```