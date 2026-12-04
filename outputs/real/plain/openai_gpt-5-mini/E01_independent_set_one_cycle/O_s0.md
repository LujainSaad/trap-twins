```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    it = iter(data)
    try:
        n = next(it)
    except StopIteration:
        return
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

    dp0 = [0] * (n + 1)  # max sum in subtree if u not chosen
    dp1 = [0] * (n + 1)  # max sum in subtree if u chosen

    for u in reversed(order):
        dp1[u] = w[u]
        s0 = 0
        for v in adj[u]:
            if v == parent[u]:
                continue
            dp1[u] += dp0[v]
            dp0[u] += max(dp0[v], dp1[v])

    print(max(dp0[1], dp1[1]))

if __name__ == "__main__":
    main()
```