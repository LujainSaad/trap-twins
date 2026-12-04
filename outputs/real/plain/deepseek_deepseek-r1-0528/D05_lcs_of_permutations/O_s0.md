To solve this problem, we need to find the length of the longest common subsequence (LCS) between two given sequences. The LCS is the longest sequence that can be derived from both sequences by deleting some elements without changing the order of the remaining elements. 

### Approach
The solution involves using dynamic programming to efficiently compute the LCS length. The key idea is to use a dynamic programming array where `dp[j]` represents the length of the LCS for the subproblems considering the first `i` elements of the first sequence and the first `j` elements of the second sequence. 

1. **Initialization**: We initialize a 1D array `dp` of size `m+1` (where `m` is the length of the second sequence) with all zeros. This array will store intermediate results during the computation.
2. **Iterate through sequences**: For each element in the first sequence, we iterate through each element in the second sequence:
   - **Temporary Storage**: Store the current value of `dp[j+1]` (from the previous iteration) in a temporary variable `temp`.
   - **Match Check**: If the current elements of both sequences match, update `dp[j+1]` to be `prev + 1`, where `prev` is the value from the top-left cell of the current cell in the DP table (stored from previous computations).
   - **No Match**: If the elements do not match, update `dp[j+1]` to be the maximum of the value above it (`dp[j+1]`) or the value to the left (`dp[j]`).
   - **Update Previous**: Set `prev` to the temporary value stored earlier, which represents the top-left value for the next iteration.
3. **Result Extraction**: After processing all elements, the value at `dp[m]` gives the length of the LCS.

This approach efficiently computes the LCS length in O(n*m) time and O(m) space, making it suitable for the given constraints.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    A = list(map(int, data[2:2+n]))
    B = list(map(int, data[2+n:2+n+m]))
    
    dp = [0] * (m + 1)
    
    for i in range(n):
        prev = 0
        for j in range(m):
            temp = dp[j + 1]
            if A[i] == B[j]:
                dp[j + 1] = prev + 1
            else:
                dp[j + 1] = max(dp[j], dp[j + 1])
            prev = temp
            
    print(dp[m])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the lengths of the sequences, followed by the sequences themselves.
2. **Dynamic Programming Array**: The `dp` array is initialized to store intermediate results. Its size is `m+1` to accommodate the second sequence's length.
3. **Processing Sequences**: For each element in the first sequence, the algorithm processes each element in the second sequence:
   - **Temporary Storage**: The current value of `dp[j+1]` is stored in `temp` to remember the top-left value from the previous row.
   - **Element Match**: If elements from both sequences match, the current DP value is updated to `prev + 1`, leveraging the result from the previous matching elements.
   - **Element Mismatch**: If elements do not match, the current DP value is updated to the maximum of the left or top values in the DP table, representing the best result so far.
   - **Update Previous**: The `prev` variable is updated to `temp`, ensuring the top-left value is correctly carried forward for the next iteration.
4. **Output Result**: The final value in the DP array, `dp[m]`, holds the length of the longest common subsequence, which is printed as the result.

This approach efficiently computes the solution using dynamic programming with optimized space complexity, making it suitable for large input sizes.