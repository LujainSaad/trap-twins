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
    coins.sort()
    INF = 10**9
    dp = [INF] * (X + 1)
    dp[0] = 0
    for value in range(1, X + 1):
        for c in coins:
            if c > value:
                break
            if dp[value - c] + 1 < dp[value]:
                dp[value] = dp[value - c] + 1
    print(dp[X])

if __name__ == "__main__":
    main()
```