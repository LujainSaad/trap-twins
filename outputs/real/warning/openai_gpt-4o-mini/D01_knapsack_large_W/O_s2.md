To solve the 0/1 Knapsack problem as described, we can use dynamic programming. The idea is to maintain a DP array where each index represents the maximum value that can be achieved with a specific weight limit. 

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Create a DP array of size `W + 1` initialized to zero. This array will store the maximum value that can be achieved for each weight from `0` to `W`.

2. **Iterate through items**: For each item, we will update the DP array in reverse order (from `W` down to the item's weight). This is to ensure that each item is only considered once.

3. **Update DP array**: For each weight `j` from `W` down to the weight of the current item, we check if including the item would yield a higher value than not including it. The formula used is:
   \[
   dp[j] = \max(dp[j], dp[j - w_i] + v_i)
   \]
   where `w_i` is the weight of the current item and `v_i` is its value.

4. **Result**: After processing all items, the maximum value that can be achieved with the weight limit `W` will be found in `dp[W]`.

Here's the complete Python program implementing the above logic:

```python
def knapsack(n, W, items):
    # Create a DP array to store the maximum value for each weight limit
    dp = [0] * (W + 1)
    
    # Process each item
    for weight, value in items:
        # Update the DP array in reverse order
        for j in range(W, weight - 1, -1):
            dp[j] = max(dp[j], dp[j - weight] + value)
    
    # The maximum value for weight limit W
    return dp[W]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and W
    n, W = map(int, data[0].split())
    
    # Read items
    items = []
    for i in range(1, n + 1):
        wi, vi = map(int, data[i].split())
        items.append((wi, vi))
    
    # Get the maximum value
    result = knapsack(n, W, items)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
- We define a function `knapsack` that takes the number of items `n`, the maximum weight `W`, and a list of items (each represented as a tuple of weight and value).
- We read the input data and parse it into the required format.
- Finally, we call the `knapsack` function and print the result.

### Complexity:
- **Time Complexity**: O(n * W), where `n` is the number of items and `W` is the maximum weight. This is efficient given the constraints.
- **Space Complexity**: O(W) for the DP array. 

This solution efficiently computes the maximum value that can be achieved without exceeding the weight limit using dynamic programming principles.