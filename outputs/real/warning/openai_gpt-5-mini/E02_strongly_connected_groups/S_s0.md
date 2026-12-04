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
    parent = list(range(n+1))
    size = [1] * (n+1)
    components = n

    def find(x):
        # iterative with path halving
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for _ in range(m):
        try:
            u = int(next(it))
            v = int(next(it))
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