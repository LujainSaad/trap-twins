To solve the problem of finding the length of the longest common subsequence (LCS) between two sequences, we can use dynamic programming. The idea is to create a 2D table where each entry `dp[i][j]` represents the length of the LCS of the first `i` elements of the first sequence and the first `j` elements of the second sequence.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Create a 2D list `dp` with dimensions `(n+1) x (m+1)` initialized to zero. This accounts for the base case where either sequence is empty.

2. **Filling the DP Table**:
   - Iterate through each element of both sequences.
   - If the elements at the current indices of both sequences are equal, then the value at `dp[i][j]` will be `dp[i-1][j-1] + 1`.
   - If they are not equal, then `dp[i][j]` will be the maximum of `dp[i-1][j]` and `dp[i][j-1]`.

3. **Result**: The value at `dp[n][m]` will give us the length of the longest common subsequence.

Here's the complete Python program implementing this approach:

```python
def longest_common_subsequence(n, m, a, b):
    # Create a 2D DP array with (n+1) x (m+1) dimensions
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    # Fill the DP table
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:  # Compare elements (1-indexed in dp)
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # The length of the longest common subsequence is in dp[n][m]
    return dp[n][m]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    # Read the sequences
    a = list(map(int, data[1].split()))
    b = list(map(int, data[2].split()))
    
    # Get the length of the longest common subsequence
    result = longest_common_subsequence(n, m, a, b)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
- The function `longest_common_subsequence` takes the lengths of the two sequences and the sequences themselves as input.
- It initializes a DP table and fills it according to the rules of LCS.
- Finally, it returns the length of the LCS, which is printed in the main block after reading input from standard input.

### Complexity:
- The time complexity of this solution is O(n * m), where `n` and `m` are the lengths of the two sequences.
- The space complexity is also O(n * m) due to the DP table. However, it can be optimized to O(min(n, m)) if needed by using only two rows.