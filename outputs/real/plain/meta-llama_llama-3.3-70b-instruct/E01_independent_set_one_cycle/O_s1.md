```python
import sys

def dfs(node, parent, graph, weights, dp):
    """
    Perform DFS traversal from the given node and update dp values.
    
    :param node: Current node
    :param parent: Parent node
    :param graph: Adjacency list representation of the graph
    :param weights: Population weights of each node
    :param dp: Dynamic programming table to store maximum population
    """
    # Initialize dp values for the current node
    dp[node][0] = 0  # No tower at the current node
    dp[node][1] = weights[node]  # Tower at the current node

    # Iterate over all neighbors of the current node
    for neighbor in graph[node]:
        if neighbor != parent:
            # Recursively perform DFS traversal from the neighbor
            dfs(neighbor, node, graph, weights, dp)

            # Update dp values for the current node based on the neighbor's dp values
            dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])
            dp[node][1] += dp[neighbor][0]

def main():
    # Read input
    n = int(sys.stdin.readline())
    weights = list(map(int, sys.stdin.readline().split()))

    # Create an adjacency list representation of the graph
    graph = [[] for _ in range(n)]
    for _ in range(n - 1):
        u, v = map(int, sys.stdin.readline().split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)

    # Initialize dynamic programming table
    dp = [[0, 0] for _ in range(n)]

    # Perform DFS traversal from an arbitrary node (in this case, node 0)
    dfs(0, -1, graph, weights, dp)

    # Print the maximum total population
    print(max(dp[0][0], dp[0][1]))

if __name__ == "__main__":
    main()
```