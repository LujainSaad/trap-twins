Here's a complete Python program that solves the "Night Patrol" problem using dynamic programming. The program reads the number of houses and the amount of coins in each house, then calculates the maximum coins the thief can take without triggering the alarm.

```python
def max_coins(n, coins):
    if n == 0:
        return 0
    if n == 1:
        return coins[0]
    
    # Create a dp array to store the maximum coins that can be taken up to each house
    dp = [0] * n
    dp[0] = coins[0]
    dp[1] = max(coins[0], coins[1])
    
    for i in range(2, n):
        dp[i] = max(dp[i-1], dp[i-2] + coins[i])
    
    return dp[n-1]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    coins = list(map(int, data[1].split()))
    
    result = max_coins(n, coins)
    print(result)
```

### Explanation of the Code:

1. **Function Definition**: The function `max_coins(n, coins)` calculates the maximum coins that can be taken without triggering the alarm.
   - If there are no houses (`n == 0`), it returns `0`.
   - If there is one house, it returns the coins in that house.
   - For two houses, it returns the maximum of the coins in the two houses.

2. **Dynamic Programming Array**: An array `dp` is created where `dp[i]` represents the maximum coins that can be taken from the first `i+1` houses.
   - `dp[0]` is initialized with the coins from the first house.
   - `dp[1]` is initialized with the maximum of the first two houses.

3. **Filling the DP Array**: A loop iterates from the third house to the last house, updating the `dp` array based on whether the thief robs the current house or skips it.

4. **Input Handling**: The program reads input from standard input, splits it into lines, and processes it to extract the number of houses and the list of coins.

5. **Output**: Finally, it prints the maximum coins that can be taken.

### Example Usage:
To run this program, you would typically provide input in the specified format. For example:

```
5
2 7 9 3 1
```

The output will be:

```
12
```

This indicates that the maximum coins the thief can take without triggering the alarm is 12.