```python
def longest_common_subsequence(a, b):
    """
    This function calculates the length of the longest common subsequence of two sequences.
    
    Args:
        a (list): The first sequence.
        b (list): The second sequence.
    
    Returns:
        int: The length of the longest common subsequence.
    """
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]


def main():
    # Read input
    m, n = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    # Calculate the length of the longest common subsequence
    length = longest_common_subsequence(a, b)

    # Print the result
    print(length)


if __name__ == "__main__":
    main()
```