To solve the problem of maximizing the total population of villages with guard towers under the constraint that no two adjacent villages can have a tower, we can use a dynamic programming approach on trees. This problem can be modeled using a depth-first search (DFS) to traverse the tree structure.

Here's a step-by-step breakdown of the approach:

1. **Tree Representation**: We will represent the villages and roads using an adjacency list since the input describes a tree (n villages and n-1 roads).

2. **Dynamic Programming States**:
   - We will maintain two states for each village:
     - `dp[v][0]`: The maximum population we can achieve if village `v` does not have a tower.
     - `dp[v][1]`: The maximum population we can achieve if village `v` has a tower.

3. **Recursion with DFS**:
   - For each village, we will recursively calculate the values of `dp` for its children.
   - If a village has a tower, we can add its population to the maximum populations of its children where they do not have towers.
   - If a village does not have a tower, we can take the maximum of either state (having or not having a tower) from its children.

4. **Base Case**: For leaf nodes, if they have a tower, their value is their population, and if they do not have a tower, their value is zero.

5. **Final Calculation**: After processing all villages, the answer will be the maximum of having or not having a tower at the root village.

Here is the complete Python program implementing the above logic:

```python
def main():
    import sys
    from collections import defaultdict
    
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    populations = list(map(int, data[1].split()))
    
    # Create the adjacency list for the tree
    tree = defaultdict(list)
    
    for i in range(2, n + 1):
        u, v = map(int, data[i].split())
        tree[u - 1].append(v - 1)
        tree[v - 1].append(u - 1)
    
    # dp[v][0] -> max population if village v does not have a tower
    # dp[v][1] -> max population if village v has a tower
    dp = [[0, 0] for _ in range(n)]
    
    def dfs(v, parent):
        dp[v][1] = populations[v]  # If we place a tower here, start with its population
        dp[v][0] = 0  # If we do not place a tower here
        
        for neighbor in tree[v]:
            if neighbor == parent:
                continue
            dfs(neighbor, v)
            # If we place a tower in v, we can only take dp[neighbor][0]
            dp[v][1] += dp[neighbor][0]
            # If we do not place a tower in v, we can take the max of both states from the neighbor
            dp[v][0] += max(dp[neighbor][0], dp[neighbor][1])
    
    # Start DFS from the root node (0)
    dfs(0, -1)
    
    # The answer is the maximum of placing a tower or not at the root
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and construct the tree using an adjacency list.
- We define a `dfs` function that calculates the `dp` values for each village recursively.
- Finally, we print the maximum population that can be achieved by either placing a tower or not at the root village. 

This solution efficiently computes the result in O(n) time, which is suitable given the constraints.