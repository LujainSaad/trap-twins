```python
def count_subsets(n, S, nums):
    """
    Count the subsets of indices whose elements add up to exactly S.

    Args:
    n (int): The number of integers.
    S (int): The target sum.
    nums (list): A list of integers.

    Returns:
    int: The count of subsets modulo 10^9 + 7.
    """
    MOD = 10**9 + 7
    dp = [[0] * (S + 1) for _ in range(n + 1)]
    dp[0][0] = 1

    for i in range(1, n + 1):
        for j in range(S + 1):
            dp[i][j] = dp[i - 1][j]
            if j >= nums[i - 1]:
                dp[i][j] = (dp[i][j] + dp[i - 1][j - nums[i - 1]]) % MOD

    return dp[n][S]


def main():
    n, S = map(int, input().split())
    nums = list(map(int, input().split()))
    count = count_subsets(n, S, nums)
    print(count)


if __name__ == "__main__":
    main()
```