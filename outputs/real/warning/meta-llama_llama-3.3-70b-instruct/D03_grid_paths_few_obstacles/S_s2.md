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
        shelves.add((ri-1, ci-1))

    dp = [[0]*w for _ in range(h)]
    dp[0][0] = 1

    for i in range(h):
        for j in range(w):
            if (i, j) in shelves:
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