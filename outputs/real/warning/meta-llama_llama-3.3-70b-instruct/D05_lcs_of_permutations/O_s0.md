```python
def longest_common_subsequence(n, m, a, b):
    """
    This function calculates the length of the longest common subsequence of two sequences.
    
    Parameters:
    n (int): The length of the first sequence.
    m (int): The length of the second sequence.
    a (list): The first sequence.
    b (list): The second sequence.
    
    Returns:
    int: The length of the longest common subsequence.
    """
    # Create a 2D array to store the lengths of common subsequences.
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # Iterate over the elements of both sequences.
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            # If the current elements are equal, the length of the common subsequence increases by 1.
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            # If the current elements are not equal, the length of the common subsequence is the maximum of the lengths without the current elements.
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # The length of the longest common subsequence is stored in the bottom-right corner of the array.
    return dp[n][m]


# Read the input.
n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

# Calculate and print the length of the longest common subsequence.
print(longest_common_subsequence(n, m, a, b))
```