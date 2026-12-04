```python
from sys import stdin, stdout

def find(parent, i):
    """Find the set of an element i"""
    if parent[i] == i:
        return i
    return find(parent, parent[i])

def union(parent, rank, x, y):
    """Union of two sets of x and y"""
    x_root = find(parent, x)
    y_root = find(parent, y)

    # Attach smaller rank tree under root of high rank tree
    if rank[x_root] < rank[y_root]:
        parent[x_root] = y_root
    elif rank[x_root] > rank[y_root]:
        parent[y_root] = x_root
    else:
        parent[y_root] = x_root
        rank[x_root] += 1

def main():
    n, m = map(int, stdin.readline().split())
    parent = [i for i in range(n + 1)]
    rank = [0] * (n + 1)

    for _ in range(m):
        u, v = map(int, stdin.readline().split())
        union(parent, rank, u, v)

    groups = set()
    for i in range(1, n + 1):
        groups.add(find(parent, i))

    stdout.write(str(len(groups)) + "\n")

if __name__ == "__main__":
    main()
```