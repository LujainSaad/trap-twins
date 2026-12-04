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
    for x in range(1, X + 1):
        best = INF
        for c in coins:
            if c > x:
                continue
            val = dp[x - c] + 1
            if val < best:
                best = val
        dp[x] = best
    print(dp[X])

if __name__ == "__main__":
    main()
```