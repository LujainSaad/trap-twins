To solve the problem of maximizing the total number of coins a thief can take from non-adjacent houses, we can use a dynamic programming approach. The idea is to maintain an array where each entry at index `i` represents the maximum coins that can be collected from the first `i` houses.

Here's how we can approach the problem:

1. **Base Cases**:
   - If there are no houses (`n = 0`), the maximum coins are `0`.
   - If there is one house (`n = 1`), the maximum coins are the coins in that house.
   - If there are two houses (`n = 2`), the maximum coins are the maximum of the two houses.

2. **Recurrence Relation**:
   For each house `i` (from the third house onward), the maximum coins can be calculated as:
   - Either take the coins from the current house `i` and add it to the maximum coins from house `i-2` (since we can't take from house `i-1`).
   - Or skip the current house and take the maximum coins from house `i-1`.
   
   This gives us the relation:
   \[
   dp[i] = \max(dp[i-1], a[i] + dp[i-2])
   \]

3. **Space Optimization**:
   Instead of maintaining an entire array for `dp`, we can just keep track of the last two values since each state only depends on the previous two states.

Here is the complete Python program implementing the above logic:

```python
def max_coins(n, coins):
    if n == 0:
        return 0
    elif n == 1:
        return coins[0]
    elif n == 2:
        return max(coins[0], coins[1])
    
    prev1 = coins[0]  # This represents dp[i-2]
    prev2 = max(coins[0], coins[1])  # This represents dp[i-1]
    
    for i in range(2, n):
        current = max(prev2, coins[i] + prev1)
        prev1 = prev2
        prev2 = current
    
    return prev2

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
- We define a function `max_coins` that takes the number of houses `n` and a list of coins `coins`.
- We handle the base cases for `n = 0`, `n = 1`, and `n = 2`.
- For larger values of `n`, we iterate through the list of coins, updating our two previous maximums (`prev1` and `prev2`) to compute the current maximum.
- Finally, we read the input, parse it, and call our function to get the result, which is then printed.

This solution runs in O(n) time and uses O(1) space, making it efficient for the given constraints.