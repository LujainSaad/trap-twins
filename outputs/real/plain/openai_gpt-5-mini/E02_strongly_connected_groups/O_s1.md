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
    size = [1]*(n+1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    components = n
    for _ in range(m):
        try:
            u = next(it)
            v = next(it)
        except StopIteration:
            break
        ru = find(u)
        rv = find(v)
        if ru != rv:
            # union by size
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            components -= 1

    print(components)

if __name__ == "__main__":
    main()
```