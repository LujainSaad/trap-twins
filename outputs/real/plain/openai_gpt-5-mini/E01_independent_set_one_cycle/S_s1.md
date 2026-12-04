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
    f = [0] * (n + 1)
    for i in range(1, n+1):
        f[i] = next(it)
    adj = [[] for _ in range(n+1)]
    for _ in range(n-1):
        u = next(it); v = next(it)
        adj[u].append(v)
        adj[v].append(u)

    parent = [0] * (n + 1)
    order = []
    stack = [1]
    parent[1] = 0
    while stack:
        u = stack.pop()
        order.append(u)
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                stack.append(v)

    dp0 = [0] * (n + 1)  # u not invited
    dp1 = [0] * (n + 1)  # u invited

    for u in reversed(order):
        s0 = 0
        s1 = f[u]
        for v in adj[u]:
            if v == parent[u]:
                continue
            s0 += max(dp0[v], dp1[v])
            s1 += dp0[v]
        dp0[u] = s0
        dp1[u] = s1

    ans = max(dp0[1], dp1[1])
    print(ans)

if __name__ == "__main__":
    main()
```