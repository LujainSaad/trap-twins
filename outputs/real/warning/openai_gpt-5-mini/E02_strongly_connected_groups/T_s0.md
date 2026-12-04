```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    adj = [[] for _ in range(n)]
    radj = [[] for _ in range(n)]
    for _ in range(m):
        u = int(next(it)) - 1
        v = int(next(it)) - 1
        adj[u].append(v)
        radj[v].append(u)

    visited = bytearray(n)
    order = []

    for i in range(n):
        if visited[i]:
            continue
        # iterative DFS to produce finishing order
        stack_nodes = [i]
        stack_idx = [0]
        visited[i] = 1
        while stack_nodes:
            v = stack_nodes[-1]
            idx = stack_idx[-1]
            if idx < len(adj[v]):
                u = adj[v][idx]
                stack_idx[-1] = idx + 1
                if not visited[u]:
                    visited[u] = 1
                    stack_nodes.append(u)
                    stack_idx.append(0)
            else:
                stack_nodes.pop()
                stack_idx.pop()
                order.append(v)

    visited2 = bytearray(n)
    comp_count = 0
    for v in reversed(order):
        if visited2[v]:
            continue
        comp_count += 1
        # DFS on reversed graph to mark component
        stack = [v]
        visited2[v] = 1
        while stack:
            x = stack.pop()
            for u in radj[x]:
                if not visited2[u]:
                    visited2[u] = 1
                    stack.append(u)

    print(comp_count)

if __name__ == "__main__":
    main()
```