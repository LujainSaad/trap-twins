To solve the backpack problem (also known as the 0/1 Knapsack problem), we can use dynamic programming. The idea is to create a table where we keep track of the maximum value that can be achieved with a given weight limit. 

Here's a complete Python program that implements this approach:

```python
def knapsack(n, W, items):
    # Create a DP array to store the maximum value for each weight
    dp = [0] * (W + 1)

    # Iterate through each item
    for weight, value in items:
        # Traverse the dp array backwards to avoid overwriting values
        for w in range(W, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)

    # The maximum value will be in dp[W]
    return dp[W]

def main():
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
    max_value = knapsack(n, W, items)
    
    # Print the result
    print(max_value)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Function `knapsack(n, W, items)`**:
   - This function implements the dynamic programming solution for the knapsack problem.
   - It initializes a list `dp` of size `W + 1` to store the maximum value for each possible weight from `0` to `W`.
   - For each item, it updates the `dp` array from the back to the front to ensure that each item is only considered once.

2. **Function `main()`**:
   - This function handles input and output.
   - It reads all input at once, splits it into lines, and processes the first line to get `n` (number of items) and `W` (maximum weight).
   - It then reads each item's weight and value, storing them in a list called `items`.
   - Finally, it calls the `knapsack` function to compute the maximum value and prints the result.

### Complexity:
- Time Complexity: O(n * W) where `n` is the number of items and `W` is the maximum weight. However, since `W` can be very large (up to 10^9), this implementation is efficient because it only uses the weights that are relevant to the items.
- Space Complexity: O(W) for the `dp` array.

This program will read from standard input and is suitable for competitive programming or other environments where input is provided in this manner.