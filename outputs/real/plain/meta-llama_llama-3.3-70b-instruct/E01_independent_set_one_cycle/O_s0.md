```python
import sys
from collections import defaultdict

def dfs(node, parent, graph, weights, dp):
    """
    Perform DFS traversal and calculate the maximum population for each node.
    
    :param node: Current node
    :param parent: Parent node
    :param graph: Adjacency list representation of the graph
    :param weights: Population of each village
    :param dp: Dictionary to store the maximum population for each node
    """
    # Initialize the maximum population for the current node
    dp[node][0] = 0  # Without tower
    dp[node][1] = weights[node]  # With tower

    # Traverse all neighbors of the current node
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

    # Create an adjacency list representation of the graph
    graph = defaultdict(list)
    for _ in range(n - 1):
        u, v = map(int, sys.stdin.readline().strip().split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)

    # Initialize a dictionary to store the maximum population for each node
    dp = [[0, 0] for _ in range(n)]

    # Perform DFS traversal starting from node 0
    dfs(0, -1, graph, weights, dp)

    # Print the maximum total population
    print(max(dp[0][0], dp[0][1]))

if __name__ == "__main__":
    main()
```