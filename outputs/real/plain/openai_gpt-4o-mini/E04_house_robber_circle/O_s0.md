Here's a complete Python program that solves the "Night Patrol" problem using dynamic programming. The program reads the number of houses and the amount of coins in each house, then calculates the maximum coins the thief can take without triggering the alarm.

```python
def max_coins(n, coins):
    if n == 0:
        return 0
    if n == 1:
        return coins[0]
    
    # Create a dp array to store the maximum coins that can be taken up to house i
    dp = [0] * n
    dp[0] = coins[0]
    dp[1] = max(coins[0], coins[1])
    
    for i in range(2, n):
        dp[i] = max(dp[i-1], dp[i-2] + coins[i])
    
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

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the number of houses `n`, and the subsequent elements are the amounts of coins in each house.
  
2. **Dynamic Programming Array**: We create a `dp` array where `dp[i]` represents the maximum coins that can be collected from the first `i+1` houses. 

3. **Base Cases**:
   - If there are no houses (`n == 0`), the maximum coins is `0`.
   - If there is one house, the maximum coins is the amount in that house.

4. **Recurrence Relation**: For each house from the third one onward, the maximum coins can be calculated as:
   - Either take the maximum coins from the previous house (`dp[i-1]`), or
   - Take the coins from the current house plus the maximum coins from the house before the previous one (`dp[i-2] + coins[i]`).

5. **Final Result**: The maximum coins that can be taken without triggering the alarm is stored in `dp[n-1]`, which is printed as the output.

### Complexity:
- **Time Complexity**: O(n), where n is the number of houses, since we iterate through the list of houses once.
- **Space Complexity**: O(n) for the `dp` array. However, this can be optimized to O(1) by only keeping track of the last two values instead of the entire array if needed.