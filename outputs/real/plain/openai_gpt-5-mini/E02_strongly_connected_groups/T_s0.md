```python
#!/usr/bin/env python3
import sys
sys.setrecursionlimit(1 << 20)

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)
    g = [[] for _ in range(n+1)]
    for _ in range(m):
        u = next(it); v = next(it)
        g[u].append(v)

    disc = [0]*(n+1)
    low = [0]*(n+1)
    onstack = [False]*(n+1)
    stack = []
    time = 0
    scc_count = 0

    sys.setrecursionlimit(1 << 25)
    def dfs(u):
        nonlocal time, scc_count
        time += 1
        disc[u] = low[u] = time
        stack.append(u)
        onstack[u] = True
        for v in g[u]:
            if disc[v] == 0:
                dfs(v)
                if low[v] < low[u]:
                    low[u] = low[v]
            elif onstack[v]:
                if disc[v] < low[u]:
                    low[u] = disc[v]
        if low[u] == disc[u]:
            # root of SCC
            while True:
                w = stack.pop()
                onstack[w] = False
                if w == u:
                    break
            scc_count += 1

    for i in range(1, n+1):
        if disc[i] == 0:
            dfs(i)

    print(scc_count)

if __name__ == "__main__":
    main()
```