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
    parent = list(range(n+1))
    rank = [0]*(n+1)
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        ra = find(a)
        rb = find(b)
        if ra == rb:
            return
        if rank[ra] < rank[rb]:
            parent[ra] = rb
        else:
            parent[rb] = ra
            if rank[ra] == rank[rb]:
                rank[ra] += 1

    for _ in range(m):
        try:
            u = next(it)
            v = next(it)
        except StopIteration:
            break
        union(u, v)

    roots = set()
    for i in range(1, n+1):
        roots.add(find(i))
    print(len(roots))

if __name__ == "__main__":
    main()
```