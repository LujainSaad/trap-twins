```python
def find_parent(parent, i):
    """Finds the parent of a node in the Union-Find data structure."""
    if parent[i] == i:
        return i
    return find_parent(parent, parent[i])

def union(parent, rank, x, y):
    """Unites two nodes in the Union-Find data structure."""
    x_root = find_parent(parent, x)
    y_root = find_parent(parent, y)

    if rank[x_root] < rank[y_root]:
        parent[x_root] = y_root
    elif rank[x_root] > rank[y_root]:
        parent[y_root] = x_root
    else:
        parent[y_root] = x_root
        rank[x_root] += 1

def main():
    """Solves the Friend Circles problem."""
    n, m = map(int, input().split())
    parent = list(range(n))
    rank = [0] * n

    for _ in range(m):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        union(parent, rank, u, v)

    friend_circles = len(set(find_parent(parent, i) for i in range(n)))
    print(friend_circles)

if __name__ == "__main__":
    main()
```