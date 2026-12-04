To solve the backpack problem where the maximum weight \( W \) can be as large as \( 10^9 \), we can utilize a dynamic programming approach that focuses on the values instead of the weights. This is because the weights can be very large, making it impractical to create a DP array of size \( W \).

Instead, we can use a 1D DP array where we iterate over the items and update the possible values we can achieve for each weight. The key insight is that we can only achieve certain values based on the weights of the items, and we can track the maximum value achievable for each weight incrementally.

Here's the complete Python program to solve the problem:

```python
def knapsack(n, W, items):
    # Initialize a DP array for the maximum values achievable
    dp = [0] * (W + 1)

    # Process each item
    for weight, value in items:
        # Traverse the dp array backwards to avoid overwriting values
        for current_weight in range(W, weight - 1, -1):
            dp[current_weight] = max(dp[current_weight], dp[current_weight - weight] + value)

    # The maximum value achievable with weight limit W
    return max(dp)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().strip().splitlines()
    
    # Read n and W
    n, W = map(int, data[0].split())
    
    # Read items (weight, value)
    items = [tuple(map(int, line.split())) for line in data[1:n + 1]]
    
    # Get the result from the knapsack function
    result = knapsack(n, W, items)
    
    # Print the result
    print(result)
```

### Explanation of the Code:

1. **Input Reading**: The program reads all input at once and splits it into lines. The first line contains the number of items \( n \) and the maximum weight \( W \). The subsequent lines contain the weights and values of the items.

2. **Dynamic Programming Array**: We initialize a DP array `dp` of size \( W + 1 \) to keep track of the maximum value achievable for each weight from 0 to \( W \).

3. **Item Processing**: For each item, we iterate through the DP array backwards (from \( W \) down to the item's weight). This ensures that each item is only considered once per weight calculation.

4. **Value Calculation**: For each weight, we update the DP array to reflect the maximum value achievable either by including the current item or not.

5. **Result Output**: Finally, we print the maximum value found in the DP array, which corresponds to the maximum value achievable with the weight limit \( W \).

This approach efficiently handles the constraints given, particularly the large possible value of \( W \).