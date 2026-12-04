```python
import sys

def count_subsets(n, S, a):
    """
    Count the subsets of indices whose elements add up to exactly S.

    Args:
    n (int): The number of integers.
    S (int): The target sum.
    a (list): A list of integers.

    Returns:
    int: The count of subsets modulo 10^9 + 7.
    """
    MOD = 10**9 + 7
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
    n, S = map(int, sys.stdin.readline().split())
    a = list(map(int, sys.stdin.readline().split()))
    print(count_subsets(n, S, a))

if __name__ == "__main__":
    main()
```