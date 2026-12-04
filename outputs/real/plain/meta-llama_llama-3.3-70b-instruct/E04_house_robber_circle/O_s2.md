```python
def max_coins(n, coins):
    if n == 1:
        return coins[0]
    if n == 2:
        return max(coins[0], coins[1])

    dp = [0] * n
    dp[0] = coins[0]
    dp[1] = max(coins[0], coins[1])

    for i in range(2, n):
        dp[i] = max(dp[i-1], dp[i-2] + coins[i])

    return dp[-1]

n = int(input())
coins = list(map(int, input().split()))

print(max_coins(n, coins))
```