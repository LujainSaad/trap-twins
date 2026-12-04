```python
def longest_common_subsequence(a, b):
    """
    This function calculates the length of the longest common subsequence of two sequences.
    
    Parameters:
    a (list): The first sequence.
    b (list): The second sequence.
    
    Returns:
    int: The length of the longest common subsequence.
    """
    n = len(a)
    m = len(b)
    
    # Create a 2D array to store the lengths of common subsequences
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    # Fill the 2D array in a bottom-up manner
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            # If the current elements are equal, increase the length of the common subsequence
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            # Otherwise, take the maximum length from the previous elements
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # The length of the longest common subsequence is stored in the bottom-right corner of the 2D array
    return dp[n][m]

# Read the input
n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

# Calculate and print the length of the longest common subsequence
print(longest_common_subsequence(a, b))
```