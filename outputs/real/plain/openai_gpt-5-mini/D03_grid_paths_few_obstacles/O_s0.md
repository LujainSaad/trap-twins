```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it)); w = int(next(it)); k = int(next(it))
    blocked = [[False] * (w + 1) for _ in range(h + 1)]
    for _ in range(k):
        r = int(next(it)); c = int(next(it))
        if 1 <= r <= h and 1 <= c <= w:
            blocked[r][c] = True
    MOD = 10**9 + 7
    dp = [[0] * (w + 1) for _ in range(h + 1)]
    dp[1][1] = 0 if blocked[1][1] else 1
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if i == 1 and j == 1:
                continue
            if blocked[i][j]:
                dp[i][j] = 0
            else:
                dp[i][j] = (dp[i-1][j] + dp[i][j-1]) % MOD
    print(dp[h][w] % MOD)

if __name__ == "__main__":
    main()
```