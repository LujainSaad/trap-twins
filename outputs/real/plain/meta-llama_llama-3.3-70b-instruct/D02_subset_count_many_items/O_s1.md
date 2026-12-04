```python
import sys

def count_subsets(n, S, a):
    MOD = 10**9 + 7
    dp = [0] * (S + 1)
    dp[0] = 1

    for i in range(n):
        for j in range(S, a[i] - 1, -1):
            dp[j] = (dp[j] + dp[j - a[i]]) % MOD

    return dp[S]

def main():
    n, S = map(int, sys.stdin.readline().split())
    a = list(map(int, sys.stdin.readline().split()))

    print(count_subsets(n, S, a))

if __name__ == "__main__":
    main()
```