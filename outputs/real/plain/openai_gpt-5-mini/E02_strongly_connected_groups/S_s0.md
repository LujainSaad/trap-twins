```python
#!/usr/bin/env python3
import sys

class DSU:
    def __init__(self, n):
        self.parent = list(range(n+1))
        self.rank = [0]*(n+1)
    def find(self, x):
        p = self.parent
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x
    def union(self, a, b):
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return
        if self.rank[ra] < self.rank[rb]:
            self.parent[ra] = rb
        else:
            self.parent[rb] = ra
            if self.rank[ra] == self.rank[rb]:
                self.rank[ra] += 1

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)
    dsu = DSU(n)
    for _ in range(m):
        try:
            u = next(it)
            v = next(it)
        except StopIteration:
            break
        dsu.union(u, v)
    roots = set(dsu.find(i) for i in range(1, n+1))
    print(len(roots))

if __name__ == "__main__":
    main()
```