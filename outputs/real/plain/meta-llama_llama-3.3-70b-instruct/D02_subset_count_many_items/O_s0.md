```python
import sys

def count_subsets(nums, target):
    MOD = 10**9 + 7
    n = len(nums)
    dp = [[0]*(target + 1) for _ in range(n + 1)]
    dp[0][0] = 1

    for i in range(1, n + 1):
        for j in range(target + 1):
            dp[i][j] = dp[i - 1][j]
            if j >= nums[i - 1]:
                dp[i][j] += dp[i - 1][j - nums[i - 1]]
                dp[i][j] %= MOD

    return dp[n][target]

def main():
    n, target = map(int, sys.stdin.readline().split())
    nums = list(map(int, sys.stdin.readline().split()))
    print(count_subsets(nums, target))

if __name__ == "__main__":
    main()
```