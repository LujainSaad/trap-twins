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
    parent = [-1] * (n + 1)  # parent[x] < 0 means root and stores -size

    def find(x):
        while parent[x] >= 0:
            if parent[parent[x]] >= 0:
                parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra = find(a)
        rb = find(b)
        if ra == rb:
            return
        # union by size: attach smaller to larger
        if parent[ra] > parent[rb]:  # remember sizes are negative
            ra, rb = rb, ra
        parent[ra] += parent[rb]
        parent[rb] = ra

    for _ in range(m):
        try:
            u = int(next(it))
            v = int(next(it))
        except StopIteration:
            break
        union(u, v)

    groups = sum(1 for i in range(1, n+1) if parent[i] < 0)
    print(groups)

if __name__ == "__main__":
    main()
```