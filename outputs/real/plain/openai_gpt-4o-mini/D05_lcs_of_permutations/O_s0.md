Here's a complete Python program that solves the problem of finding the length of the longest common subsequence (LCS) between two sequences. The program uses dynamic programming to efficiently compute the result.

```python
def longest_common_subsequence(n, m, a, b):
    # Create a 2D array to store lengths of longest common subsequence
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    # Fill the dp array
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # The length of the longest common subsequence will be in dp[n][m]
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

### Explanation:
1. **Dynamic Programming Table**: We create a 2D list `dp` where `dp[i][j]` will hold the length of the longest common subsequence of the first `i` elements of sequence `a` and the first `j` elements of sequence `b`.

2. **Filling the Table**:
   - If the elements `a[i-1]` and `b[j-1]` are equal, then we can extend the LCS found so far by 1, hence `dp[i][j] = dp[i-1][j-1] + 1`.
   - If they are not equal, we take the maximum LCS possible by either ignoring the current element of `a` or `b`, thus `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`.

3. **Input Handling**: The program reads the input directly from standard input, which is suitable for competitive programming environments.

4. **Output**: Finally, the length of the longest common subsequence is printed.

This program efficiently computes the LCS in O(n * m) time complexity, which is feasible given the constraints (1 ≤ n, m ≤ 3000).