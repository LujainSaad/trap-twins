```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it); m = next(it)
    adj = [[] for _ in range(n+1)]
    radj = [[] for _ in range(n+1)]
    for _ in range(m):
        u = next(it); v = next(it)
        adj[u].append(v)
        radj[v].append(u)

    visited = [False]*(n+1)
    order = []

    # First pass: iterative DFS to get finishing order
    for s in range(1, n+1):
        if not visited[s]:
            stack = [s]
            while stack:
                v = stack.pop()
                if v > 0:
                    if visited[v]:
                        continue
                    visited[v] = True
                    stack.append(-v)  # marker for post-visit
                    # push neighbors
                    for to in adj[v]:
                        if not visited[to]:
                            stack.append(to)
                else:
                    order.append(-v)

    # Second pass: explore on reverse graph in reverse finishing order
    visited2 = [False]*(n+1)
    comp_count = 0
    for v in reversed(order):
        if not visited2[v]:
            comp_count += 1
            stack = [v]
            visited2[v] = True
            while stack:
                u = stack.pop()
                for to in radj[u]:
                    if not visited2[to]:
                        visited2[to] = True
                        stack.append(to)

    print(comp_count)

if __name__ == "__main__":
    main()
```