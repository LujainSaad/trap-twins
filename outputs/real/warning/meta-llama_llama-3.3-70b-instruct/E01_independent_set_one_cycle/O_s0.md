```python
import sys

def read_ints():
    return list(map(int, sys.stdin.readline().split()))

def main():
    n = int(sys.stdin.readline())
    w = read_ints()

    # Create an adjacency list representation of the tree
    tree = [[] for _ in range(n)]
    for _ in range(n - 1):
        u, v = read_ints()
        tree[u - 1].append(v - 1)
        tree[v - 1].append(u - 1)

    # Initialize dp arrays
    dp = [[0, 0] for _ in range(n)]

    # Perform DFS
    def dfs(node, parent):
        dp[node][0] = w[node]  # Include the current node
        dp[node][1] = 0  # Exclude the current node

        for child in tree[node]:
            if child != parent:
                dfs(child, node)
                dp[node][0] += dp[child][1]
                dp[node][1] += max(dp[child][0], dp[child][1])

    dfs(0, -1)

    # Print the maximum total population
    print(max(dp[0][0], dp[0][1]))

if __name__ == "__main__":
    main()
```