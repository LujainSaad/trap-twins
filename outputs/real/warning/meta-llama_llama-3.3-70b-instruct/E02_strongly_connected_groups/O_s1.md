```python
from sys import stdin, stdout

def find(parent, i):
    """Find the set of an element i"""
    if parent[i] == i:
        return i
    return find(parent, parent[i])

def union(parent, rank, x, y):
    """Union of two sets of x and y"""
    xroot = find(parent, x)
    yroot = find(parent, y)

    # Attach smaller rank tree under root of high rank tree
    if rank[xroot] < rank[yroot]:
        parent[xroot] = yroot
    elif rank[xroot] > rank[yroot]:
        parent[yroot] = xroot
    else:
        parent[yroot] = xroot
        rank[xroot] += 1

def main():
    n, m = map(int, stdin.readline().split())
    parent = []
    rank = []

    # Initialize parent and rank arrays
    for i in range(n):
        parent.append(i)
        rank.append(0)

    # Read edges and perform union
    for _ in range(m):
        u, v = map(int, stdin.readline().split())
        u -= 1
        v -= 1
        union(parent, rank, u, v)

    # Count the number of groups
    groups = set()
    for i in range(n):
        groups.add(find(parent, i))

    stdout.write(str(len(groups)) + "\n")

if __name__ == "__main__":
    main()
```