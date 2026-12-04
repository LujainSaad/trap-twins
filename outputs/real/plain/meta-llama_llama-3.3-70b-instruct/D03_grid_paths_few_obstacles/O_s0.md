```python
import sys

MOD = 10**9 + 7

def read_ints():
    return map(int, sys.stdin.readline().split())

def main():
    h, w, k = read_ints()
    blocked = set()
    for _ in range(k):
        r, c = read_ints()
        blocked.add((r, c))

    dp = [[0] * (w + 1) for _ in range(h + 1)]
    dp[1][1] = 1

    for r in range(1, h + 1):
        for c in range(1, w + 1):
            if (r, c) in blocked:
                continue
            if r > 1:
                dp[r][c] = (dp[r][c] + dp[r - 1][c]) % MOD
            if c > 1:
                dp[r][c] = (dp[r][c] + dp[r][c - 1]) % MOD

    print(dp[h][w])

if __name__ == "__main__":
    main()
```