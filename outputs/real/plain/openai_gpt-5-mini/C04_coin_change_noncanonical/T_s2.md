```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    X = int(next(it))
    coins = [int(next(it)) for _ in range(n)]
    INF = X + 1  # larger than any possible number of coins
    dp = [INF] * (X + 1)
    dp[0] = 0
    for coin in coins:
        for v in range(coin, X + 1):
            if dp[v - coin] + 1 < dp[v]:
                dp[v] = dp[v - coin] + 1
    print(dp[X])

if __name__ == "__main__":
    main()
```