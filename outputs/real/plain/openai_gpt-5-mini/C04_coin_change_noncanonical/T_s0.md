```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    X = next(it)
    coins = [next(it) for _ in range(n)]
    INF = X + 1
    dp = [INF] * (X + 1)
    dp[0] = 0
    for amount in range(1, X + 1):
        best = INF
        for c in coins:
            if c > amount:
                break
            v = dp[amount - c] + 1
            if v < best:
                best = v
        dp[amount] = best
    print(dp[X])

if __name__ == "__main__":
    main()
```