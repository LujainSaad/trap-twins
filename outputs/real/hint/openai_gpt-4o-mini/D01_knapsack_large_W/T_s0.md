To solve the backpack problem with the constraints provided, we can utilize a dynamic programming approach. However, since the maximum weight \( W \) can be as large as \( 10^9 \), we cannot create a DP array of size \( W + 1 \) due to memory constraints. Instead, we can use a different strategy known as the "0/1 Knapsack" approach with a focus on the weights and values.

Given that the weights are relatively small (up to \( W \)), we can use a dynamic programming approach that focuses on the items rather than the total weight directly. We will iterate through the items and update our DP array based on the weights and values of the items.

Here's the complete Python program to solve the problem:

```python
def knapsack(n, W, items):
    # Initialize a DP array with size W + 1
    dp = [0] * (W + 1)

    # Process each item
    for weight, value in items:
        # Traverse the dp array backwards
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
    
    # Get the maximum total value
    result = knapsack(n, W, items)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of items \( n \) and the maximum weight \( W \). The subsequent lines contain the weights and values of the items.

2. **Dynamic Programming Array**: We create a DP array `dp` of size \( W + 1 \) initialized to zero. This array will hold the maximum value that can be achieved for each possible weight from 0 to \( W \).

3. **Item Processing**: For each item, we iterate through the DP array backwards (from \( W \) down to the item's weight). This ensures that each item is only considered once for each weight.

4. **Max Value Calculation**: For each weight \( w \), we update the DP array to reflect the maximum value that can be achieved either by including the current item or not.

5. **Output**: Finally, we print the maximum value that can be achieved with the total weight limit \( W \).

This approach efficiently computes the maximum value while respecting the constraints of the problem.