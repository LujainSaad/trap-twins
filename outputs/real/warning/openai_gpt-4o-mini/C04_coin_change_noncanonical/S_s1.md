To solve the problem of finding the minimum number of stamps needed to achieve an exact total of `X` using stamps of given values, we can utilize a dynamic programming approach. The idea is to build up a solution for all values from `0` to `X` using the available stamp values.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We create an array `dp` where `dp[i]` will store the minimum number of stamps needed to achieve the value `i`. We initialize `dp[0]` to `0` (since no stamps are needed to make the value `0`) and all other entries to infinity (or a large number) to signify that those values are initially unreachable.

2. **Dynamic Programming Transition**: For each stamp value, we iterate through all possible totals from that stamp value up to `X`. For each total, we check if using the current stamp can reduce the number of stamps needed to achieve that total.

3. **Final Result**: After processing all stamp values, `dp[X]` will contain the minimum number of stamps needed to achieve the total `X`. If `dp[X]` remains infinity, it means it's impossible to form that total with the given stamps.

Here's the complete Python program implementing this approach:

```python
def min_stamps(n, X, stamps):
    # Initialize the dp array with infinity
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 stamps needed to make 0 value

    # Fill the dp array
    for stamp in stamps:
        for value in range(stamp, X + 1):
            dp[value] = min(dp[value], dp[value - stamp] + 1)

    # The result is in dp[X], if it's still infinity, return -1 or some indication
    return dp[X] if dp[X] != float('inf') else -1

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

# First line contains n and X
n, X = map(int, data[0].split())
# Second line contains the stamp values
stamps = list(map(int, data[1].split()))

# Get the minimum number of stamps
result = min_stamps(n, X, stamps)

# Print the result
print(result)
```

### Explanation of the Code:
- We define a function `min_stamps` that takes the number of stamp types `n`, the target value `X`, and the list of stamp values.
- We initialize a list `dp` to keep track of the minimum number of stamps needed for each value up to `X`.
- We iterate through each stamp and update the `dp` array based on the current stamp's value.
- Finally, we check the value of `dp[X]` to determine the minimum number of stamps needed and print the result.

### Complexity:
- The time complexity of this solution is O(n * X), where `n` is the number of different stamp values and `X` is the target value. Given the constraints, this approach is efficient and feasible.