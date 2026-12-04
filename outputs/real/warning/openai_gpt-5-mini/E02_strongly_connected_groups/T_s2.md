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
    rev = [[] for _ in range(n+1)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        adj[u].append(v)
        rev[v].append(u)

    visited = [False]*(n+1)
    order = []

    # iterative DFS to get finish order
    for s in range(1, n+1):
        if not visited[s]:
            stack = [(s, 0)]
            visited[s] = True
            while stack:
                v, i = stack[-1]
                if i < len(adj[v]):
                    nei = adj[v][i]
                    stack[-1] = (v, i+1)
                    if not visited[nei]:
                        visited[nei] = True
                        stack.append((nei, 0))
                else:
                    stack.pop()
                    order.append(v)

    visited2 = [False]*(n+1)
    comp_count = 0
    # process in reverse finish order
    for v in reversed(order):
        if not visited2[v]:
            comp_count += 1
            stack = [v]
            visited2[v] = True
            while stack:
                u = stack.pop()
                for w in rev[u]:
                    if not visited2[w]:
                        visited2[w] = True
                        stack.append(w)

    print(comp_count)

if __name__ == "__main__":
    main()
```