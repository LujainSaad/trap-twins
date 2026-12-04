```python
def longest_common_subsequence(n, m, a, b):
    """
    This function calculates the length of the longest common subsequence of two sequences.
    
    Args:
    n (int): The length of the first sequence.
    m (int): The length of the second sequence.
    a (list): The first sequence.
    b (list): The second sequence.
    
    Returns:
    int: The length of the longest common subsequence.
    """
    
    # Create a 2D array to store the lengths of common subsequences.
    # The array has (n + 1) rows and (m + 1) columns.
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    # Iterate over the rows of the array.
    for i in range(1, n + 1):
        # Iterate over the columns of the array.
        for j in range(1, m + 1):
            # If the current elements of the sequences are equal, the length of the common subsequence
            # is one more than the length of the common subsequence without these elements.
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            # If the current elements are not equal, the length of the common subsequence is the maximum
            # of the lengths of the common subsequences without the current element of the first sequence
            # and without the current element of the second sequence.
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # The length of the longest common subsequence is stored in the last cell of the array.
    return dp[n][m]

# Read the input.
n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

# Calculate and print the length of the longest common subsequence.
print(longest_common_subsequence(n, m, a, b))
```