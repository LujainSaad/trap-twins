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

def count_friend_circles(n, friendships):
    """Counts the number of friend circles in a school."""
    parent = [i for i in range(n + 1)]
    rank = [0] * (n + 1)

    for u, v in friendships:
        union(parent, rank, u, v)

    friend_circles = set()
    for i in range(1, n + 1):
        friend_circles.add(find_parent(parent, i))

    return len(friend_circles)

if __name__ == "__main__":
    n, m = map(int, input().split())
    friendships = [tuple(map(int, input().split())) for _ in range(m)]

    print(count_friend_circles(n, friendships))
```