```python
import sys

MOD = 10**9 + 7

def read_ints():
    return map(int, sys.stdin.readline().split())

def main():
    n, S = read_ints()
    a = list(read_ints())

    dp = [0] * (S + 1)
    dp[0] = 1

    for i in range(n):
        for j in range(S, a[i] - 1, -1):
            dp[j] = (dp[j] + dp[j - a[i]]) % MOD

    print(dp[S])

if __name__ == "__main__":
    main()
```