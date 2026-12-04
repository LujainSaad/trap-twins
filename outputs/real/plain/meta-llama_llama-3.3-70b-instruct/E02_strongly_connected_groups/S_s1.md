```python
def find(parent, i):
    """Finds the set of an element i"""
    if parent[i] == i:
        return i
    return find(parent, parent[i])

def union(parent, rank, x, y):
    """Performs union of two sets of x and y"""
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

def count_friend_circles(n, friendships):
    """Counts the number of friend circles"""
    parent = [i for i in range(n + 1)]
    rank = [0] * (n + 1)

    for u, v in friendships:
        union(parent, rank, u, v)

    # Count the number of distinct sets
    friend_circles = set()
    for i in range(1, n + 1):
        friend_circles.add(find(parent, i))

    return len(friend_circles)

def main():
    n, m = map(int, input().split())
    friendships = [tuple(map(int, input().split())) for _ in range(m)]
    print(count_friend_circles(n, friendships))

if __name__ == "__main__":
    main()
```