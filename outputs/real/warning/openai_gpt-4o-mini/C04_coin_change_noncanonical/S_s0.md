To solve the problem of finding the minimum number of stamps needed to achieve a total value of X using stamps of given values, we can use a dynamic programming approach. The key idea is to maintain an array where each index represents the minimum number of stamps needed to achieve that index value.

Here's a step-by-step breakdown of the solution:

1. **Initialization**: We create an array `dp` where `dp[i]` will store the minimum number of stamps needed to achieve the value `i`. We initialize `dp[0]` to `0` (since no stamps are needed to achieve a total of `0`) and all other entries to infinity (or a large number) since we haven't computed them yet.

2. **Dynamic Programming Transition**: For each stamp value, we iterate through all possible totals from the stamp value up to X. For each total, we check if using the current stamp can reduce the number of stamps needed to achieve that total.

3. **Final Output**: After processing all stamp values, the value at `dp[X]` will give us the minimum number of stamps needed to achieve the total value X. If `dp[X]` is still infinity, it means it's not possible to achieve that total with the given stamps.

Here is the complete Python program implementing this logic:

```python
def min_stamps(n, X, stamps):
    # Initialize the dp array with a large number (infinity)
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 stamps needed to make value 0

    # Iterate over each stamp value
    for stamp in stamps:
        # Update the dp array for all values from stamp to X
        for value in range(stamp, X + 1):
            dp[value] = min(dp[value], dp[value - stamp] + 1)

    # The answer is in dp[X], if it's still infinity, it means we can't form X
    return dp[X] if dp[X] != float('inf') else -1

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

# First line contains n and X
n, X = map(int, data[0].split())
# Second line contains the stamp values
stamps = list(map(int, data[1].split()))

# Get the result
result = min_stamps(n, X, stamps)

# Print the result
print(result)
```

### Explanation of the Code:
- We define a function `min_stamps` that takes the number of stamp types `n`, the target value `X`, and a list of stamp values.
- We initialize the `dp` array and set the base case.
- We loop through each stamp and update the `dp` array accordingly.
- Finally, we check the value at `dp[X]` to determine the minimum number of stamps needed and print the result.

### Complexity:
- **Time Complexity**: O(n * X), where n is the number of different stamp values and X is the target value.
- **Space Complexity**: O(X) for the `dp` array.

This approach efficiently computes the minimum number of stamps needed to achieve the desired total value.