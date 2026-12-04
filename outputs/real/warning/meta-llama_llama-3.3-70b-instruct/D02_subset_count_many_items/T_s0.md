```python
MOD = 10**9 + 7

def count_subsets(n, S, a):
    dp = [[0] * (S + 1) for _ in range(n + 1)]
    dp[0][0] = 1

    for i in range(1, n + 1):
        for j in range(S + 1):
            dp[i][j] = dp[i - 1][j]
            if j >= a[i - 1]:
                dp[i][j] += dp[i - 1][j - a[i - 1]]
                dp[i][j] %= MOD

    return dp[n][S]

def main():
    n, S = map(int, input().split())
    a = list(map(int, input().split()))
    print(count_subsets(n, S, a))

if __name__ == "__main__":
    main()
```