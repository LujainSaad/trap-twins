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
        u = data[idx]; v = data[idx + 1]; idx += 2
        adj[u].append(v)
        adj[v].append(u)

    dp0 = [0] * (n + 1)  # max fun if node not taken
    dp1 = [0] * (n + 1)  # max fun if node taken

    # iterative DFS post-order
    stack = [(1, 0, 0)]  # (node, parent, state) state 0 = enter, 1 = exit
    while stack:
        node, parent, state = stack.pop()
        if state == 0:
            stack.append((node, parent, 1))
            for nei in adj[node]:
                if nei != parent:
                    stack.append((nei, node, 0))
        else:
            s0 = 0
            s1 = f[node]
            for nei in adj[node]:
                if nei == parent:
                    continue
                s0 += max(dp0[nei], dp1[nei])
                s1 += dp0[nei]
            dp0[node] = s0
            dp1[node] = s1

    print(max(dp0[1], dp1[1]))

if __name__ == "__main__":
    main()
```