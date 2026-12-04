To solve the problem of maximizing the total population of villages with guard towers while ensuring that no two adjacent villages both have a tower, we can model the villages and roads as a graph. The problem can be approached using a graph traversal technique, specifically Depth-First Search (DFS) or Breadth-First Search (BFS), to determine the maximum independent set of nodes (villages) in the graph.

Here's a complete Python program that implements this solution:

```python
def main():
    import sys
    from collections import defaultdict

    input = sys.stdin.read
    data = input().splitlines()

    n = int(data[0])
    populations = list(map(int, data[1].split()))
    
    graph = defaultdict(list)

    for i in range(2, n + 2):
        u, v = map(int, data[i].split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)

    # To store the maximum population we can get with or without the current village
    dp = [[0, 0] for _ in range(n)]

    def dfs(v, parent):
        dp[v][0] = 0  # Not taking this village
        dp[v][1] = populations[v]  # Taking this village

        for neighbor in graph[v]:
            if neighbor == parent:
                continue
            dfs(neighbor, v)
            dp[v][0] += max(dp[neighbor][0], dp[neighbor][1])  # Max of taking or not taking the neighbor
            dp[v][1] += dp[neighbor][0]  # If we take this village, we cannot take the neighbor

    # Start DFS from village 0 (or any village, since the graph is connected)
    dfs(0, -1)

    # The answer is the max of taking or not taking the root village
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: We read all input at once and split it into lines. The first line gives us the number of villages `n`, the second line gives the populations, and the subsequent lines describe the roads between villages.

2. **Graph Representation**: We use a dictionary of lists (`defaultdict`) to represent the graph, where each village points to a list of its connected villages.

3. **Dynamic Programming Array**: We maintain a `dp` array where `dp[v][0]` represents the maximum population we can achieve without placing a tower in village `v`, and `dp[v][1]` represents the maximum population with a tower in village `v`.

4. **Depth-First Search (DFS)**: We perform a DFS starting from an arbitrary village (village 0). For each village, we calculate the maximum populations based on whether we place a tower in that village or not, considering its neighbors.

5. **Result Calculation**: Finally, we take the maximum of the two possibilities for the starting village (whether we place a tower there or not) and print the result.

This approach efficiently computes the maximum population that can be protected by guard towers while adhering to the constraints of the problem. The time complexity is O(n), which is suitable given the problem constraints.