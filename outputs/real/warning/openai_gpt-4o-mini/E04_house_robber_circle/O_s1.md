To solve the problem of maximizing the number of coins a thief can take from a row of houses without triggering alarms from entering two neighboring houses, we can use a dynamic programming approach. The idea is to maintain an array where each entry represents the maximum coins that can be collected up to that house.

Here's a step-by-step breakdown of the approach:

1. **Dynamic Programming Array**: We'll create an array `dp` where `dp[i]` represents the maximum coins that can be collected from the first `i` houses.

2. **Recurrence Relation**:
   - If the thief decides to rob the `i-th` house, he cannot rob the `(i-1)-th` house. Thus, the total coins collected would be the coins in the `i-th` house plus the maximum coins collected from the first `i-2` houses: `dp[i] = coins[i] + dp[i-2]`.
   - If the thief skips the `i-th` house, the total coins would just be the maximum coins collected from the first `i-1` houses: `dp[i] = dp[i-1]`.
   - Therefore, the relation becomes: 
     \[
     dp[i] = \max(dp[i-1], coins[i] + (dp[i-2] \text{ if } i > 1 \text{ else } 0))
     \]

3. **Base Cases**:
   - For the first house, the maximum coins are simply the coins in that house: `dp[0] = coins[0]`.
   - For the second house, the maximum coins are the maximum of the first house or the second house: `dp[1] = max(coins[0], coins[1])`.

4. **Final Result**: The answer will be found in `dp[n-1]`, which gives the maximum coins that can be collected from all `n` houses.

Here's the complete Python program implementing this logic:

```python
def max_coins(n, coins):
    if n == 0:
        return 0
    elif n == 1:
        return coins[0]
    
    # Create a dp array to store the maximum coins up to each house
    dp = [0] * n
    dp[0] = coins[0]
    dp[1] = max(coins[0], coins[1])
    
    for i in range(2, n):
        dp[i] = max(dp[i-1], coins[i] + dp[i-2])
    
    return dp[n-1]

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
- We read the input directly from standard input.
- The `max_coins` function implements the dynamic programming logic described above.
- Finally, we print the result which is the maximum coins that can be collected without triggering alarms.

### Complexity:
- **Time Complexity**: O(n), since we iterate through the list of houses once.
- **Space Complexity**: O(n), due to the storage of the `dp` array. However, we could optimize this to O(1) by only keeping track of the last two values needed for the computation.