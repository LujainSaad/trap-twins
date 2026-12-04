```python
import sys

def dfs(node, parent, graph, weights, dp):
    """
    Perform DFS traversal and calculate the maximum population that can be achieved
    by placing guard towers in the subtree rooted at the current node.
    """
    # Initialize the maximum population for the current node
    dp[node][0] = 0  # No tower in the current node
    dp[node][1] = weights[node]  # Tower in the current node

    # Iterate over all neighbors of the current node
    for neighbor in graph[node]:
        if neighbor != parent:
            # Recursively calculate the maximum population for the neighbor
            dfs(neighbor, node, graph, weights, dp)

            # Update the maximum population for the current node
            dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])
            dp[node][1] += dp[neighbor][0]

def main():
    # Read the number of villages
    n = int(sys.stdin.readline().strip())

    # Read the population of each village
    weights = list(map(int, sys.stdin.readline().strip().split()))

    # Initialize the graph as an adjacency list
    graph = [[] for _ in range(n)]

    # Read the roads between villages
    for _ in range(n - 1):
        u, v = map(int, sys.stdin.readline().strip().split())
        u -= 1
        v -= 1
        graph[u].append(v)
        graph[v].append(u)

    # Initialize the dynamic programming table
    dp = [[0, 0] for _ in range(n)]

    # Perform DFS traversal from an arbitrary node (in this case, node 0)
    dfs(0, -1, graph, weights, dp)

    # Print the maximum total population
    print(max(dp[0][0], dp[0][1]))

if __name__ == "__main__":
    main()
```