To solve the backpack problem, we can use a dynamic programming approach. The problem is a classic example of the 0/1 knapsack problem where we need to maximize the total value of items that can be carried without exceeding a given weight limit.

Given the constraints:
- The number of items \( n \) can go up to 100.
- The maximum weight \( W \) can be as large as \( 10^9 \).

Since \( W \) is very large, we cannot use a direct array of size \( W \) for our dynamic programming solution. Instead, we will use a dictionary to store only the reachable weights and their corresponding maximum values.

Here's a complete Python program that implements this approach:

```python
def knapsack(n, W, items):
    # Initialize a dictionary to store the maximum value for each weight
    dp = {0: 0}  # Base case: 0 weight has 0 value

    for weight, value in items:
        # We need to iterate in reverse to avoid overwriting values we still need to use
        current_dp = list(dp.items())
        for current_weight, current_value in current_dp:
            new_weight = current_weight + weight
            new_value = current_value + value
            
            if new_weight <= W:
                if new_weight not in dp:
                    dp[new_weight] = new_value
                else:
                    dp[new_weight] = max(dp[new_weight], new_value)

    # The maximum value is the maximum value in the dp dictionary
    return max(dp.values())

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

# First line contains n and W
n, W = map(int, data[0].split())
items = []

# Next n lines contain wi and vi
for i in range(1, n + 1):
    wi, vi = map(int, data[i].split())
    items.append((wi, vi))

# Calculate the maximum value
result = knapsack(n, W, items)

# Print the result
print(result)
```

### Explanation of the Code:
1. **Input Handling**: We read all input at once and split it into lines. The first line gives us \( n \) (number of items) and \( W \) (maximum weight). The subsequent lines provide the weights and values of the items.

2. **Dynamic Programming Dictionary**: We use a dictionary `dp` where keys are weights and values are the maximum values achievable with those weights. We start with `dp[0] = 0`, meaning that with 0 weight, the maximum value is 0.

3. **Iterating Over Items**: For each item, we create a list of current weights and their values. We then iterate through this list in reverse order to ensure that we do not use the same item multiple times in our calculations.

4. **Updating the Dictionary**: For each weight-value pair, we calculate the new weight and new value if we include the current item. If the new weight does not exceed \( W \), we update the dictionary to reflect the maximum value for that weight.

5. **Result Calculation**: Finally, we return the maximum value found in the dictionary.

This approach efficiently handles the constraints and provides the correct maximum value for the backpack problem.