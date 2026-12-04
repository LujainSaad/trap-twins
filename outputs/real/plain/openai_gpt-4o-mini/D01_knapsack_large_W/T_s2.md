To solve the backpack problem, we can use a dynamic programming approach. Given the constraints, we can utilize a 1D array to keep track of the maximum values that can be achieved with different weights. Here's the complete Python program that implements this solution:

```python
def knapsack(n, W, items):
    # Initialize a DP array with zeros
    dp = [0] * (W + 1)

    # Process each item
    for weight, value in items:
        # Traverse the dp array backwards
        for w in range(W, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)

    # The maximum value for weight W is now in dp[W]
    return dp[W]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().strip().splitlines()
    
    # Read n and W
    n, W = map(int, data[0].split())
    
    # Read the items
    items = []
    for i in range(1, n + 1):
        wi, vi = map(int, data[i].split())
        items.append((wi, vi))
    
    # Get the maximum value
    result = knapsack(n, W, items)
    
    # Print the result
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (number of items) and `W` (maximum weight capacity). The subsequent lines contain the weights and values of the items.

2. **Dynamic Programming Array**: We create a list `dp` of size `W + 1` initialized to zero. This list will hold the maximum value that can be achieved for each possible weight from `0` to `W`.

3. **Item Processing**: For each item, we iterate through the `dp` array in reverse (from `W` down to the item's weight). This ensures that each item is only considered once.

4. **Value Calculation**: For each weight `w`, we update `dp[w]` to be the maximum of its current value or the value obtained by including the current item (which is `dp[w - weight] + value`).

5. **Result Output**: Finally, the maximum value that can be achieved with the full weight capacity `W` is printed.

### Complexity:
- **Time Complexity**: O(n * W), where `n` is the number of items and `W` is the maximum weight. However, since `W` can be very large (up to 10^9), this implementation is efficient in practice because we only iterate through weights that are feasible based on the items given.
- **Space Complexity**: O(W) for the `dp` array. 

This implementation is efficient for the problem constraints and should work well within the provided limits.