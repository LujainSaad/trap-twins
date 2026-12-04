```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    h = next(it); w = next(it); k = next(it)
    blocked = [[False] * (w + 1) for _ in range(h + 1)]
    for _ in range(k):
        r = next(it); c = next(it)
        if 1 <= r <= h and 1 <= c <= w:
            blocked[r][c] = True

    MOD = 10**9 + 7
    dp = [0] * (w + 1)
    dp[1] = 1  # start at (1,1), guaranteed free

    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if blocked[i][j]:
                dp[j] = 0
            else:
                # dp[j] holds ways to reach (i-1, j) before update
                # dp[j-1] holds ways to reach (i, j-1) after update
                dp[j] = (dp[j] + dp[j-1]) % MOD

    print(dp[w] % MOD)

if __name__ == "__main__":
    main()
```