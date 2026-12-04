To solve the problem of maximizing the total population of villages with guard towers while ensuring that no two adjacent villages have towers, we can use a dynamic programming approach on trees. The idea is to traverse the tree using Depth First Search (DFS) and maintain two states for each village: one for when a tower is built in that village and one for when it is not.

Here's a complete Python program that implements this solution:

```python
def main():
    import sys
    from collections import defaultdict

    input = sys.stdin.read
    data = input().splitlines()

    n = int(data[0])
    populations = list(map(int, data[1].split()))
    
    # Create an adjacency list for the tree
    graph = defaultdict(list)
    for i in range(2, n + 1):
        u, v = map(int, data[i].split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)

    # Dynamic programming arrays
    dp = [[0, 0] for _ in range(n)]  # dp[i][0] = max population without tower at i, dp[i][1] = with tower at i

    def dfs(node, parent):
        dp[node][1] = populations[node]  # If we place a tower here, start with its population
        for neighbor in graph[node]:
            if neighbor == parent:
                continue
            dfs(neighbor, node)
            dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])  # Max of placing or not placing a tower in the neighbor
            dp[node][1] += dp[neighbor][0]  # If we place a tower here, we can't place in the neighbor

    # Start DFS from the root node (0)
    dfs(0, -1)

    # The answer is the maximum of placing a tower at the root or not
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Reading**: We read the number of villages and their populations. We also read the roads connecting the villages to build an adjacency list representation of the tree.

2. **Dynamic Programming Setup**: We create a `dp` array where `dp[i][0]` represents the maximum population we can achieve without placing a tower in village `i`, and `dp[i][1]` represents the maximum population with a tower in village `i`.

3. **DFS Function**: We define a recursive DFS function that:
   - Initializes the population for the case where a tower is placed in the current village.
   - Recursively processes each neighbor (child) of the current village.
   - Updates the `dp` values based on whether we place a tower in the current village or not.

4. **Final Calculation**: After the DFS completes, we take the maximum of the two states for the root village to get the final result.

### Complexity:
- **Time Complexity**: O(n), since we visit each village and each road exactly once.
- **Space Complexity**: O(n), for the adjacency list and the `dp` array.

This solution efficiently handles the constraints provided in the problem statement.