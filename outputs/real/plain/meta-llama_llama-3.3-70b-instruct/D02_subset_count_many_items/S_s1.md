```python
import sys
input = sys.stdin.readline

MOD = 10**9 + 7

def solve():
    n, S = map(int, input().split())
    a = list(map(int, input().split()))

    dp = [0] * (S + 1)
    dp[0] = 1

    for i in range(n):
        for j in range(S, a[i] - 1, -1):
            dp[j] = (dp[j] + dp[j - a[i]]) % MOD

    print(dp[S])

if __name__ == "__main__":
    solve()
```