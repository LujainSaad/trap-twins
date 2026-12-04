```python
import sys

def min_coins(n, X, coins):
    dp = [float('inf')] * (X + 1)
    dp[0] = 0

    for coin in coins:
        for i in range(coin, X + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[X]

def main():
    n, X = map(int, sys.stdin.readline().split())
    coins = list(map(int, sys.stdin.readline().split()))

    result = min_coins(n, X, coins)
    print(result)

if __name__ == "__main__":
    main()
```