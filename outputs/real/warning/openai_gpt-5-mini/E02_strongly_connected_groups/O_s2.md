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
    parent = list(range(n))
    size = [1]*n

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
        if size[ra] < size[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        size[ra] += size[rb]

    for _ in range(m):
        try:
            u = next(it) - 1
            v = next(it) - 1
        except StopIteration:
            break
        if 0 <= u < n and 0 <= v < n:
            union(u, v)

    # Count distinct roots
    roots = set(find(i) for i in range(n))
    print(len(roots))

if __name__ == "__main__":
    main()
```