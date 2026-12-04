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
    for i in range(1, n+1):
        w[i] = next(it)
    adj = [[] for _ in range(n+1)]
    for _ in range(n-1):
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

    dp0 = [0] * (n + 1)  # u not chosen
    dp1 = [0] * (n + 1)  # u chosen

    for u in reversed(order):
        s0 = 0
        s1 = w[u]
        for v in adj[u]:
            if v == parent[u]:
                continue
            s1 += dp0[v]
            # if u not chosen, child may be chosen or not
            if dp0[v] >= dp1[v]:
                s0 += dp0[v]
            else:
                s0 += dp1[v]
        dp0[u] = s0
        dp1[u] = s1

    res = dp0[1] if dp0[1] >= dp1[1] else dp1[1]
    print(res)

if __name__ == "__main__":
    main()
```