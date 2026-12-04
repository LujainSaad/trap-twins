```python
import sys

def read_ints():
    return list(map(int, sys.stdin.readline().split()))

def main():
    MOD = 10**9 + 7
    n, S = read_ints()
    prices = read_ints()

    dp = [0] * (S + 1)
    dp[0] = 1

    for price in prices:
        for i in range(S, price - 1, -1):
            dp[i] = (dp[i] + dp[i - price]) % MOD

    print(dp[S])

if __name__ == "__main__":
    main()
```