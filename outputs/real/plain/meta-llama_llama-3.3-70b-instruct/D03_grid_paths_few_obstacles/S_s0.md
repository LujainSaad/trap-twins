```python
import sys

MOD = 10**9 + 7

def read_ints():
    return map(int, sys.stdin.readline().split())

def main():
    h, w, k = read_ints()
    shelves = set()
    for _ in range(k):
        ri, ci = read_ints()
        shelves.add((ri, ci))

    dp = [[0] * (w + 1) for _ in range(h + 1)]
    dp[1][1] = 1

    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if (i, j) in shelves:
                continue
            if i < h:
                dp[i + 1][j] = (dp[i + 1][j] + dp[i][j]) % MOD
            if j < w:
                dp[i][j + 1] = (dp[i][j + 1] + dp[i][j]) % MOD

    print(dp[h][w])

if __name__ == "__main__":
    main()
```