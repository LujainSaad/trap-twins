```python
from sys import stdin, stdout

def find(parent, i):
    """Finds the set of an element i"""
    if parent[i] == i:
        return i
    return find(parent, parent[i])

def union(parent, rank, x, y):
    """Performs union of two sets of x and y"""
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
    parent = [i for i in range(n+1)]
    rank = [0]*(n+1)

    for _ in range(m):
        u, v = map(int, stdin.readline().split())
        union(parent, rank, u, v)

    circles = set()
    for i in range(1, n+1):
        circles.add(find(parent, i))

    stdout.write(str(len(circles)) + "\n")

if __name__ == "__main__":
    main()
```