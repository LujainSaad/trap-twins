To solve the problem of maximizing the number of coins a thief can take from houses arranged in a row without triggering alarms from stealing from two neighboring houses, we can use a dynamic programming approach. 

Here's a step-by-step breakdown of the solution:

1. **Understanding the Problem**: The thief can either choose to rob a house or skip it. If he robs house `i`, he cannot rob house `i-1`. This leads to a decision-making process where for each house, we decide whether to include its coins in our total or not.

2. **Dynamic Programming Table**: We can maintain a DP array where `dp[i]` represents the maximum coins that can be obtained from the first `i` houses. The recurrence relation can be defined as:
   - If the thief robs house `i`, he adds its coins to the maximum coins from `i-2` houses: `dp[i] = coins[i] + dp[i-2]`
   - If the thief skips house `i`, he simply takes the maximum coins from `i-1` houses: `dp[i] = dp[i-1]`
   - Thus, the relation becomes: 
     \[
     dp[i] = \max(dp[i-1], coins[i] + (dp[i-2] \text{ if } i > 1 \text{ else } 0))
     \]

3. **Base Cases**: 
   - For the first house, `dp[0] = coins[0]`
   - For the second house, `dp[1] = \max(coins[0], coins[1])`

4. **Space Optimization**: Instead of maintaining an entire array for `dp`, we can just keep track of the last two values since `dp[i]` only depends on `dp[i-1]` and `dp[i-2]`.

5. **Implementation**: We will read the input, process it according to the above logic, and print the result.

Here's the complete Python program implementing the above logic:

```python
def max_coins(n, coins):
    if n == 0:
        return 0
    elif n == 1:
        return coins[0]
    
    # Initialize the first two values
    prev2 = coins[0]  # This is dp[i-2]
    prev1 = max(coins[0], coins[1])  # This is dp[i-1]
    
    for i in range(2, n):
        current = max(prev1, coins[i] + prev2)
        prev2 = prev1
        prev1 = current
    
    return prev1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    coins = list(map(int, data[1:n+1]))
    
    result = max_coins(n, coins)
    print(result)
```

### Explanation of the Code:
- We define a function `max_coins` that takes the number of houses and a list of coins.
- We handle the base cases for 0 and 1 house directly.
- We iterate through the list of houses starting from the third house, updating our two previous maximums (`prev1` and `prev2`) based on the recurrence relation.
- Finally, we read the input, parse it, and call our function to get the result, which we print.

This solution is efficient with a time complexity of O(n) and a space complexity of O(1), making it suitable for the input constraints provided.