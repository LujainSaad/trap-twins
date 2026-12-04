To solve the backpack problem (also known as the 0/1 Knapsack problem), we can use dynamic programming. The idea is to build a table where each entry `dp[i][j]` represents the maximum value that can be achieved with the first `i` items and a maximum weight of `j`.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Create a 2D list `dp` where `dp[i][j]` will store the maximum value that can be achieved with the first `i` items and a total weight limit of `j`.

2. **Filling the DP Table**:
   - If we do not include the current item, the value remains the same as without this item: `dp[i][j] = dp[i-1][j]`.
   - If we include the current item (only if its weight is less than or equal to `j`), we add its value to the maximum value achievable with the remaining weight: `dp[i][j] = max(dp[i][j], dp[i-1][j - wi] + vi)`.

3. **Result Extraction**: The maximum value that can be achieved with all `n` items and weight limit `W` will be found in `dp[n][W]`.

Here's the complete Python program implementing this approach:

```python
def knapsack(n, W, items):
    # Create a DP table with (n+1) x (W+1)
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    # Fill the DP table
    for i in range(1, n + 1):
        wi, vi = items[i - 1]  # weight and value of the i-th item
        for j in range(W + 1):
            # If we do not take the item
            dp[i][j] = dp[i - 1][j]
            # If we take the item (only if it fits)
            if wi <= j:
                dp[i][j] = max(dp[i][j], dp[i - 1][j - wi] + vi)

    # The answer is in dp[n][W]
    return dp[n][W]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and W
    n, W = map(int, data[0].split())
    
    # Read the items
    items = []
    for i in range(1, n + 1):
        wi, vi = map(int, data[i].split())
        items.append((wi, vi))
    
    # Calculate the maximum value
    result = knapsack(n, W, items)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
- The `knapsack` function initializes a 2D list `dp` and fills it according to the dynamic programming approach described.
- The main part of the program reads input, prepares the list of items, and calls the `knapsack` function to compute the maximum value.
- Finally, it prints the result.

### Complexity:
- **Time Complexity**: O(n * W) where `n` is the number of items and `W` is the maximum weight.
- **Space Complexity**: O(n * W) for the DP table. However, this can be optimized to O(W) by using a single-dimensional array if needed.