To solve the problem of maximizing the total population of villages with guard towers under the constraint that no two adjacent villages can both have a tower, we can use a dynamic programming approach on trees. The idea is to use depth-first search (DFS) to explore the tree structure and maintain two states for each village:

1. The maximum population if a tower is built in the current village.
2. The maximum population if no tower is built in the current village.

Here's a complete Python program that implements this solution:

```python
def main():
    import sys
    from collections import defaultdict
    
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    populations = list(map(int, data[1].split()))
    
    # Build the tree
    tree = defaultdict(list)
    for i in range(2, n + 1):
        u, v = map(int, data[i].split())
        tree[u - 1].append(v - 1)
        tree[v - 1].append(u - 1)
    
    # Dynamic programming arrays
    dp = [[0, 0] for _ in range(n)]  # dp[i][0] = max population without tower, dp[i][1] = with tower
    
    def dfs(node, parent):
        dp[node][1] = populations[node]  # If we place a tower here, start with its population
        dp[node][0] = 0  # If we don't place a tower here, start with 0
        
        for neighbor in tree[node]:
            if neighbor == parent:
                continue
            dfs(neighbor, node)
            dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])  # If no tower here, take max from children
            dp[node][1] += dp[neighbor][0]  # If tower here, can't take from children with tower
    
    # Start DFS from the root node (0)
    dfs(0, -1)
    
    # The answer is the max of placing a tower at the root or not
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: The program reads the number of villages and their populations, followed by the roads connecting them.

2. **Tree Construction**: We use a `defaultdict` to represent the tree as an adjacency list.

3. **Dynamic Programming Setup**: We create a `dp` array where `dp[i][0]` represents the maximum population we can achieve if we do not place a tower in village `i`, and `dp[i][1]` represents the maximum population if we do place a tower in village `i`.

4. **DFS Function**: The `dfs` function recursively explores each village:
   - If we place a tower in the current village, we add its population and cannot place towers in its direct neighbors.
   - If we do not place a tower, we can choose to either place towers in its neighbors or not, taking the maximum of those options.

5. **Final Calculation**: After the DFS completes, we take the maximum of placing a tower at the root village or not, which gives us the desired result.

This approach efficiently computes the maximum population while adhering to the constraints of the problem, and it runs in O(n) time, which is suitable for the input limits.