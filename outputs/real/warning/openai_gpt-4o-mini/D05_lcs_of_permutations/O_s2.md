To solve the problem of finding the length of the longest common subsequence (LCS) between two sequences, we can utilize dynamic programming. The idea is to build a 2D table where each cell `dp[i][j]` represents the length of the LCS of the first `i` elements of the first sequence and the first `j` elements of the second sequence.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Create a 2D list `dp` with dimensions `(n+1) x (m+1)` initialized to zero. This accounts for the base case where one of the sequences is empty.

2. **Filling the DP Table**:
   - Iterate through each element of both sequences.
   - If the elements match (`a[i-1] == b[j-1]`), then the value of `dp[i][j]` is `1 + dp[i-1][j-1]`.
   - If they do not match, then `dp[i][j]` will be the maximum of `dp[i-1][j]` and `dp[i][j-1]`.

3. **Result Extraction**: The length of the longest common subsequence will be found in `dp[n][m]`, where `n` and `m` are the lengths of the two sequences.

Here is the complete Python program implementing the above logic:

```python
def longest_common_subsequence(n, m, a, b):
    # Create a 2D DP array with (n+1) x (m+1)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    # Fill the DP table
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # The length of the longest common subsequence
    return dp[n][m]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, m = map(int, data[0].split())
    a = list(map(int, data[1].split()))
    b = list(map(int, data[2].split()))
    
    result = longest_common_subsequence(n, m, a, b)
    print(result)
```

### Explanation of the Code:
- The function `longest_common_subsequence` takes the lengths of the two sequences and the sequences themselves as input.
- It initializes a DP table and fills it according to the rules of LCS.
- Finally, it reads input from standard input, processes it, and prints the length of the longest common subsequence.

### Complexity:
- **Time Complexity**: O(n * m), where `n` and `m` are the lengths of the two sequences.
- **Space Complexity**: O(n * m) for the DP table. 

This solution is efficient given the constraints (1 ≤ n, m ≤ 3000) and will run within acceptable limits for typical competitive programming scenarios.