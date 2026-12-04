```python
import sys

def read_ints():
    return list(map(int, sys.stdin.readline().split()))

def main():
    n = int(sys.stdin.readline())
    fun = read_ints()

    # Create an adjacency list representation of the tree
    tree = [[] for _ in range(n)]
    for _ in range(n - 1):
        u, v = read_ints()
        tree[u - 1].append(v - 1)
        tree[v - 1].append(u - 1)

    # Initialize a list to store the maximum fun for each node
    max_fun = [[0, 0] for _ in range(n)]

    # Perform a depth-first search to calculate the maximum fun for each node
    def dfs(node, parent):
        max_fun[node][0] = fun[node]  # Maximum fun when the node is included
        max_fun[node][1] = 0  # Maximum fun when the node is not included

        for child in tree[node]:
            if child != parent:
                dfs(child, node)
                max_fun[node][0] += max_fun[child][1]
                max_fun[node][1] += max(max_fun[child][0], max_fun[child][1])

    dfs(0, -1)

    # The maximum total fun is the maximum of the fun when the root node is included or not included
    print(max(max_fun[0][0], max_fun[0][1]))

if __name__ == "__main__":
    main()
```