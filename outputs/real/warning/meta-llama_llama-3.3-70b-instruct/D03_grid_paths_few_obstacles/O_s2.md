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
        blocked.add((r-1, c-1))

    dp = [[0]*w for _ in range(h)]
    dp[0][0] = 1

    for i in range(h):
        for j in range(w):
            if (i, j) == (0, 0) or (i, j) in blocked:
                continue
            if i > 0:
                dp[i][j] += dp[i-1][j]
            if j > 0:
                dp[i][j] += dp[i][j-1]
            dp[i][j] %= MOD

    print(dp[-1][-1])

if __name__ == "__main__":
    main()
```