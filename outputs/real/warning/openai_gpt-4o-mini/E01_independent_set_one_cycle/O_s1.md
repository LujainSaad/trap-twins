To solve the problem of maximizing the total population of villages with guard towers while adhering to the constraint that no two adjacent villages can both have a tower, we can use a dynamic programming approach on trees. This problem can be modeled using a depth-first search (DFS) strategy.

Here's a step-by-step breakdown of the approach:

1. **Tree Representation**: We will represent the villages and roads using an adjacency list since the input describes a tree structure.

2. **Dynamic Programming States**:
   - We will maintain two states for each village:
     - `dp[v][0]`: The maximum population we can achieve if village `v` does not have a guard tower.
     - `dp[v][1]`: The maximum population we can achieve if village `v` does have a guard tower.

3. **Recursion with DFS**:
   - For each village, we will recursively calculate the values of `dp` for its children.
   - If a village has a guard tower, we can add its population to the sum of the maximum populations of its children where they do not have towers.
   - If a village does not have a guard tower, we can take the maximum of either having or not having a tower for each of its children.

4. **Final Calculation**: After processing all villages, the result will be the maximum of having or not having a tower at the root village.

Here is the complete Python program implementing this approach:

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
    
    # dp[v][0] = max population if village v does not have a tower
    # dp[v][1] = max population if village v has a tower
    dp = [[0, 0] for _ in range(n)]
    
    def dfs(v, parent):
        dp[v][1] = populations[v]  # If we place a tower here, start with its population
        dp[v][0] = 0  # If we do not place a tower here
        
        for neighbor in graph[v]:
            if neighbor == parent:
                continue
            dfs(neighbor, v)
            dp[v][0] += max(dp[neighbor][0], dp[neighbor][1])  # Max of child having or not having a tower
            dp[v][1] += dp[neighbor][0]  # If we place a tower here, children cannot have towers
    
    # Start DFS from the root village (0)
    dfs(0, -1)
    
    # The result is the maximum of placing or not placing a tower at the root
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and construct the tree using an adjacency list.
- We define a `dfs` function that computes the `dp` values for each village recursively.
- Finally, we print the maximum population that can be achieved either by placing a tower at the root village or not.

This solution efficiently handles the constraints and computes the desired result in linear time, O(n), which is suitable given the problem's limits.