```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n, X = data[0], data[1]
    coins = data[2:2+n]
    INF = 10**9
    dp = [INF] * (X + 1)
    dp[0] = 0
    for coin in coins:
        if coin > X:
            continue
        for v in range(coin, X + 1):
            if dp[v - coin] + 1 < dp[v]:
                dp[v] = dp[v - coin] + 1
    print(dp[X])

if __name__ == "__main__":
    main()
```