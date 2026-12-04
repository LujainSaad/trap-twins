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
            if parent[v] == 0:
                parent[v] = u
                stack.append(v)

    dp0 = [0] * (n + 1)  # not take u
    dp1 = [0] * (n + 1)  # take u

    for u in reversed(order):
        sum0 = 0
        sum1 = w[u]
        for v in adj[u]:
            if v == parent[u]:
                continue
            sum0 += max(dp0[v], dp1[v])
            sum1 += dp0[v]
        dp0[u] = sum0
        dp1[u] = sum1

    ans = max(dp0[1], dp1[1])
    print(ans)

if __name__ == "__main__":
    main()
```