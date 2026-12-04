To solve the problem of maximizing the coins a thief can take from houses arranged in a circle without triggering alarms, we can utilize a dynamic programming approach. The key challenge here is to handle the circular arrangement of the houses, which means that the first and last houses are neighbors.

Here's how we can approach the problem:

1. **Linearize the Problem**: Since the houses are in a circle, we can break the problem into two cases:
   - Case 1: Include the first house and exclude the last house.
   - Case 2: Exclude the first house and include the last house.

2. **Dynamic Programming Solution**: For each case, we can use a dynamic programming array where `dp[i]` represents the maximum coins that can be collected from the first `i` houses without triggering the alarm. The recurrence relation will be:
   - `dp[i] = max(dp[i-1], dp[i-2] + coins[i])`
   This means that for each house, we can either skip it (take the maximum from the previous house) or take it (add its coins to the maximum from two houses before).

3. **Implementation**: We will implement the above logic in Python. Here’s the complete program:

```python
def max_coins(coins):
    n = len(coins)
    if n == 0:
        return 0
    if n == 1:
        return coins[0]
    
    # Helper function to calculate max coins in a linear arrangement
    def linear_max_coins(houses):
        if not houses:
            return 0
        if len(houses) == 1:
            return houses[0]
        
        dp = [0] * len(houses)
        dp[0] = houses[0]
        dp[1] = max(houses[0], houses[1])
        
        for i in range(2, len(houses)):
            dp[i] = max(dp[i-1], dp[i-2] + houses[i])
        
        return dp[-1]
    
    # Case 1: Include the first house, exclude the last house
    case1 = linear_max_coins(coins[:-1])
    # Case 2: Exclude the first house, include the last house
    case2 = linear_max_coins(coins[1:])
    
    # The result is the maximum of both cases
    return max(case1, case2)

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
coins = list(map(int, data[1:n+1]))

# Calculate and print the maximum coins
result = max_coins(coins)
print(result)
```

### Explanation of the Code:
- We define a function `max_coins` that takes a list of coins.
- Inside this function, we define a helper function `linear_max_coins` that computes the maximum coins for a linear arrangement of houses.
- We handle two cases: one including the first house and excluding the last, and the other excluding the first and including the last.
- Finally, we read the input, process it, and print the maximum coins that can be collected.

This solution efficiently computes the result in O(n) time, making it suitable for the input size constraints.