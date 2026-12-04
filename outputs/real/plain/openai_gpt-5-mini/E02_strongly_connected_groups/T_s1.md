```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)
    adj = [[] for _ in range(n+1)]
    radj = [[] for _ in range(n+1)]
    for _ in range(m):
        u = next(it); v = next(it)
        adj[u].append(v)
        radj[v].append(u)

    visited = [False] * (n+1)
    order = []

    # iterative DFS to get finishing order
    for s in range(1, n+1):
        if visited[s]:
            continue
        stack = [(s, 0)]
        while stack:
            v, idx = stack[-1]
            if not visited[v]:
                visited[v] = True
            if idx < len(adj[v]):
                w = adj[v][idx]
                stack[-1] = (v, idx + 1)
                if not visited[w]:
                    stack.append((w, 0))
            else:
                stack.pop()
                order.append(v)

    # second pass on reversed graph
    visited2 = [False] * (n+1)
    comps = 0
    for v in reversed(order):
        if visited2[v]:
            continue
        comps += 1
        stack = [v]
        visited2[v] = True
        while stack:
            u = stack.pop()
            for w in radj[u]:
                if not visited2[w]:
                    visited2[w] = True
                    stack.append(w)

    print(comps)

if __name__ == "__main__":
    main()
```