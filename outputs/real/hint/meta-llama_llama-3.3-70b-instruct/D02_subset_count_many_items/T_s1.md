```python
MOD = 10**9 + 7

def count_subsets(n, S, nums):
    dp = [0] * (S + 1)
    dp[0] = 1

    for num in nums:
        for i in range(S, num - 1, -1):
            dp[i] = (dp[i] + dp[i - num]) % MOD

    return dp[S]

n, S = map(int, input().split())
nums = list(map(int, input().split()))

print(count_subsets(n, S, nums))
```