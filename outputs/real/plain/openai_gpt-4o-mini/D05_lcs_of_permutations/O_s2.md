Here's a complete Python program that solves the problem of finding the length of the longest common subsequence (LCS) between two sequences. The program uses dynamic programming to efficiently compute the LCS length.

```python
def longest_common_subsequence(n, m, a, b):
    # Create a 2D array to store lengths of longest common subsequence
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    # Build the dp array
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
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
1. **Function Definition**: The `longest_common_subsequence` function takes the lengths of the two sequences and the sequences themselves as input.
2. **Dynamic Programming Table**: A 2D list `dp` is created where `dp[i][j]` will hold the length of the LCS of the first `i` elements of sequence `a` and the first `j` elements of sequence `b`.
3. **Filling the DP Table**:
   - If the current elements of both sequences match (`a[i-1] == b[j-1]`), the value is taken from the diagonal plus one.
   - If they do not match, the value is the maximum of the left or above cell.
4. **Input Handling**: The program reads all input at once, splits it into lines, and processes it to extract the sequences.
5. **Output**: Finally, it prints the length of the longest common subsequence.

### Complexity:
- **Time Complexity**: O(n * m), where n and m are the lengths of the two sequences.
- **Space Complexity**: O(n * m) for the DP table. 

This solution is efficient given the constraints (1 ≤ n, m ≤ 3000).