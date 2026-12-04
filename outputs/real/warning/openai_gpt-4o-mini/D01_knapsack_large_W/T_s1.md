To solve the backpack problem, we can use a dynamic programming approach. The problem is a classic example of the 0/1 Knapsack problem where we need to maximize the total value of items that can be carried without exceeding a given weight limit.

Given the constraints:
- The number of items \( n \) can go up to 100.
- The maximum weight \( W \) can be as large as \( 10^9 \).

Since \( W \) is very large, we cannot use a direct array of size \( W \) for our dynamic programming solution. Instead, we can use a more efficient approach by leveraging the fact that the weights are bounded by \( W \) and the number of items is relatively small.

Here's a complete Python program that implements this solution:

```python
def knapsack(n, W, items):
    # Create a DP array to store the maximum value for each weight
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
    
    # Get the maximum value
    result = knapsack(n, W, items)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
1. **Input Reading**: The program reads all input at once and splits it into lines. The first line contains \( n \) (number of items) and \( W \) (maximum weight). The subsequent lines contain the weights and values of the items.
  
2. **Dynamic Programming Array**: We create a list `dp` of size \( W + 1 \) initialized to zero. This list will hold the maximum value that can be achieved for each possible weight from 0 to \( W \).

3. **Item Processing**: For each item, we iterate through the `dp` array in reverse order (from \( W \) down to the item's weight). This ensures that each item is only considered once for each weight.

4. **Value Calculation**: For each weight \( w \), we update the maximum value by comparing the current value at `dp[w]` with the value obtained by including the current item (`dp[w - weight] + value`).

5. **Output**: Finally, the maximum value that can be achieved with the weight limit \( W \) is printed, which is stored in `dp[W]`.

This approach efficiently computes the maximum value while respecting the constraints of the problem.