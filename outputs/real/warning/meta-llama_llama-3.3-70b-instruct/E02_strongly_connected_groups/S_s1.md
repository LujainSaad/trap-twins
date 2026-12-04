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
    """Reads input and prints the number of friend circles."""
    n, m = map(int, input().split())
    parent = [i for i in range(n + 1)]
    rank = [0] * (n + 1)

    for _ in range(m):
        u, v = map(int, input().split())
        union(parent, rank, u, v)

    friend_circles = set()
    for i in range(1, n + 1):
        friend_circles.add(find_parent(parent, i))

    print(len(friend_circles))

if __name__ == "__main__":
    main()
```