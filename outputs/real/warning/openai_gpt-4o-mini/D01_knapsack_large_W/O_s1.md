To solve the backpack problem (also known as the 0/1 Knapsack problem), we can use dynamic programming. The idea is to build a table where each entry `dp[j]` represents the maximum value that can be achieved with a total weight of `j`.

Here's a complete Python program that implements this approach:

```python
def knapsack(n, W, items):
    # Create a DP array to store the maximum value for each weight
    dp = [0] * (W + 1)

    # Iterate over each item
    for weight, value in items:
        # Traverse the dp array backwards to avoid overwriting values
        for j in range(W, weight - 1, -1):
            dp[j] = max(dp[j], dp[j - weight] + value)

    # The maximum value for weight W will be in dp[W]
    return dp[W]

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

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (number of items) and `W` (maximum weight capacity). The subsequent lines contain the weights and values of the items.

2. **Dynamic Programming Array**: We initialize a list `dp` of size `W + 1` to store the maximum values for each possible weight from `0` to `W`.

3. **Filling the DP Array**:
   - For each item, we iterate through the `dp` array backwards (from `W` down to the item's weight). This ensures that we do not use the same item more than once.
   - For each weight `j`, we update `dp[j]` to be the maximum of its current value or the value obtained by including the current item (which is `dp[j - weight] + value`).

4. **Result**: After processing all items, `dp[W]` contains the maximum value that can be achieved with the given weight limit.

### Complexity:
- **Time Complexity**: O(n * W), where `n` is the number of items and `W` is the maximum weight.
- **Space Complexity**: O(W), as we only need a single array of size `W + 1`.

This solution efficiently computes the maximum value that can be carried in the backpack given the constraints.