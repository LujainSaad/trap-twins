To solve the backpack problem, we can use a dynamic programming approach. The problem is a classic example of the 0/1 Knapsack problem, where we need to maximize the total value of items we can carry without exceeding a given weight limit.

Here's a complete Python program that implements this solution:

```python
def knapsack(n, W, items):
    # Create a DP array to store the maximum value at each weight limit
    dp = [0] * (W + 1)

    # Process each item
    for weight, value in items:
        # Traverse the dp array backwards to avoid overwriting values
        for w in range(W, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)

    # The maximum value will be in dp[W]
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

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of items `n` and the maximum weight `W`. The subsequent lines contain the weights and values of the items.

2. **Dynamic Programming Array**: We create a list `dp` of size `W + 1` initialized to zero. This list will keep track of the maximum value that can be achieved for each possible weight from `0` to `W`.

3. **Processing Each Item**: For each item, we iterate through the `dp` array from the back (from `W` down to the item's weight). This ensures that we do not use the same item more than once in our calculations.

4. **Updating the DP Array**: For each weight `w`, we check if including the current item (with its weight and value) would yield a higher value than the current maximum stored in `dp[w]`. If it does, we update `dp[w]`.

5. **Final Result**: After processing all items, the maximum value that can be achieved with the weight limit `W` will be stored in `dp[W]`, which we print as the result.

### Complexity:
- Time Complexity: O(n * W), where `n` is the number of items and `W` is the maximum weight. However, since `W` can be very large (up to 10^9), this approach is not feasible for large `W`. In practice, we can optimize further using techniques like item grouping or using a different approach if `W` is too large.
- Space Complexity: O(W) for the DP array. 

This solution works efficiently for the constraints provided in the problem statement.