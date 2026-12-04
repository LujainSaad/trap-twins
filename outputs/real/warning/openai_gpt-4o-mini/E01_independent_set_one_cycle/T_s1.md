To solve the problem of maximizing the total population of villages with guard towers while ensuring that no two adjacent villages both have a tower, we can model the villages and roads as a graph. The villages are nodes, and the roads are edges connecting these nodes.

Given the constraints, we can use a graph traversal technique to find the maximum independent set of nodes in this graph, where the weight of each node is the population of the village it represents. The problem can be effectively solved using a Depth-First Search (DFS) approach with dynamic programming.

Here's the complete Python program to solve the problem:

```python
def main():
    import sys
    from collections import defaultdict
    
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    populations = list(map(int, data[1].split()))
    
    # Create an adjacency list for the graph
    graph = defaultdict(list)
    for i in range(2, 2 + n):
        u, v = map(int, data[i].split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)
    
    # To store the maximum population we can get with and without the current village
    dp = [[0, 0] for _ in range(n)]
    
    def dfs(node, parent):
        dp[node][0] = 0  # Maximum population if we do not take this node
        dp[node][1] = populations[node]  # Maximum population if we take this node
        
        for neighbor in graph[node]:
            if neighbor == parent:
                continue
            dfs(neighbor, node)
            dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])  # If we don't take this node, we can take or not take the neighbor
            dp[node][1] += dp[neighbor][0]  # If we take this node, we cannot take the neighbor
    
    # Start DFS from node 0 (village 1)
    dfs(0, -1)
    
    # The answer is the maximum of taking or not taking the root node
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: We read the number of villages and their populations, followed by the roads connecting the villages.

2. **Graph Representation**: We use an adjacency list to represent the graph where each village is a node and each road is an edge.

3. **Dynamic Programming Setup**: We define a `dp` array where `dp[i][0]` represents the maximum population we can achieve without placing a tower in village `i`, and `dp[i][1]` represents the maximum population with a tower in village `i`.

4. **DFS Function**: The `dfs` function traverses the graph recursively. For each village, it calculates the maximum population for both scenarios (with and without a tower) based on the populations of its neighbors.

5. **Final Calculation**: After the DFS completes, we determine the maximum population possible by either including or excluding the root village (village 1).

This approach efficiently computes the desired result in linear time relative to the number of villages and roads, making it suitable for the input size constraints.