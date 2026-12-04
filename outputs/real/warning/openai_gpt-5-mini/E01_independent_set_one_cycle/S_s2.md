```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    idx = 0
    n = data[idx]; idx += 1
    f = [0] * (n + 1)
    for i in range(1, n + 1):
        f[i] = data[idx]; idx += 1
    adj = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        u = data[idx]; v = data[idx+1]; idx += 2
        adj[u].append(v)
        adj[v].append(u)

    parent = [0] * (n + 1)
    order = []
    stack = [1]
    parent[1] = 0
    while stack:
        v = stack.pop()
        order.append(v)
        for nei in adj[v]:
            if nei != parent[v]:
                parent[nei] = v
                stack.append(nei)

    dp0 = [0] * (n + 1)  # not taken
    dp1 = [0] * (n + 1)  # taken

    for v in reversed(order):
        take = f[v]
        notake = 0
        for nei in adj[v]:
            if nei == parent[v]:
                continue
            take += dp0[nei]
            notake += max(dp0[nei], dp1[nei])
        dp1[v] = take
        dp0[v] = notake

    ans = max(dp0[1], dp1[1])
    print(ans)

if __name__ == "__main__":
    main()
```