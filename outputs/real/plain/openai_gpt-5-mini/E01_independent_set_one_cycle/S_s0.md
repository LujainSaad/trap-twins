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
    for i in range(1, n + 1):
        f[i] = next(it)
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
        v = stack.pop()
        order.append(v)
        for to in adj[v]:
            if parent[to] == 0:
                parent[to] = v
                stack.append(to)

    dp0 = [0] * (n + 1)  # not invited
    dp1 = [0] * (n + 1)  # invited
    for v in reversed(order):
        s0 = 0
        s1 = f[v]
        for to in adj[v]:
            if parent[to] == v:
                s0 += max(dp0[to], dp1[to])
                s1 += dp0[to]
        dp0[v] = s0
        dp1[v] = s1

    print(max(dp0[1], dp1[1]))

if __name__ == "__main__":
    main()
```