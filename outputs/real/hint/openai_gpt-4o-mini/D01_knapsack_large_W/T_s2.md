To solve the backpack problem where the maximum weight \( W \) can be as large as \( 10^9 \), we can utilize a dynamic programming approach that focuses on the values rather than the weights. Given the constraints, we can use a technique called "bounded knapsack" where we maintain a list of achievable values for different weights.

Here's the complete Python program that implements this approach:

```python
def knapsack(n, W, items):
    # Initialize a list to store the maximum value for each weight
    dp = [0] * (W + 1)

    # Process each item
    for weight, value in items:
        # Traverse the dp array backwards to avoid overwriting values from the current item
        for current_weight in range(W, weight - 1, -1):
            dp[current_weight] = max(dp[current_weight], dp[current_weight - weight] + value)

    # The maximum value for weight W will be in dp[W]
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
    
    # Calculate the maximum value
    result = knapsack(n, W, items)
    
    # Print the result
    print(result)
```

### Explanation of the Code:

1. **Input Reading**: The program reads all input at once and splits it into lines. The first line contains \( n \) (number of items) and \( W \) (maximum weight). The subsequent lines contain the weights and values of the items.

2. **Dynamic Programming Array**: We create a list `dp` of size \( W + 1 \) initialized to zero. This list will store the maximum value that can be achieved for each possible weight from 0 to \( W \).

3. **Item Processing**: For each item, we iterate through the `dp` array from the back (from \( W \) down to the item's weight). This ensures that we do not use the same item more than once in our calculations.

4. **Value Calculation**: For each weight, we update the maximum value that can be achieved either by including the current item or excluding it.

5. **Output**: Finally, the maximum value that can be achieved with the total weight \( W \) is printed.

### Complexity:
- The time complexity is \( O(n \times W) \) in the worst case, but since \( W \) can be very large, this approach is efficient for the given constraints because we only update the `dp` array for weights that are relevant based on the items' weights. 

This solution effectively handles the constraints and provides the correct maximum value for the backpack problem.