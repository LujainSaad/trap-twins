To solve this problem, we need to find the length of the longest common subsequence (LCS) between two sequences. The LCS is the longest sequence that can be derived from both sequences by deleting some elements without changing the order of the remaining elements. 

### Approach
1. **Problem Analysis**: The problem requires us to compute the LCS of two sequences. The classic solution involves dynamic programming (DP), where we build a 2D DP table where `dp[i][j]` represents the length of the LCS of the first `i` elements of the first sequence and the first `j` elements of the second sequence.
2. **Optimization Insight**: Given the constraints (n and m up to 3000), a standard 2D DP approach would require O(n*m) space, which is feasible but can be optimized. Instead, we use a 1D DP array to reduce space complexity to O(m). This optimization leverages the observation that only the previous row of the DP table is needed to compute the current row.
3. **Algorithm Selection**: We iterate through each element of the first sequence. For each element, we iterate through each element of the second sequence. If elements match, we update the current DP value using the diagonal value (from the previous row and previous column) plus one. If they don't match, we take the maximum value from the previous row's current column or the current row's previous column.
4. **Complexity Analysis**: The time complexity is O(n*m) due to nested loops iterating through both sequences. The space complexity is O(m) as we maintain a single array of size m+1.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2:2+n]))
    b = list(map(int, data[2+n:2+n+m]))
    
    dp = [0] * (m + 1)
    
    for i in range(n):
        prev = 0
        for j in range(m):
            temp = dp[j + 1]
            if a[i] == b[j]:
                dp[j + 1] = prev + 1
            else:
                dp[j + 1] = max(dp[j + 1], dp[j])
            prev = temp
            
    print(dp[m])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the lengths of the sequences, followed by the sequences themselves.
2. **Initialization**: A DP array `dp` of size `m+1` is initialized to zero. This array will store the length of the LCS up to the current element of the second sequence.
3. **Processing Sequences**: For each element in the first sequence (`a`), we iterate through each element in the second sequence (`b`). 
   - **Matching Elements**: If elements `a[i]` and `b[j]` match, the current DP value (`dp[j+1]`) is updated to the value of the diagonal element (stored in `prev`) plus one.
   - **Non-matching Elements**: If elements do not match, the current DP value is updated to the maximum of the value directly above (from the previous row) or the value to the left (from the current row).
4. **Updating Previous Value**: The variable `prev` is updated to the temporary value (`temp`), which holds the previous row's value for the next iteration.
5. **Output Result**: After processing all elements, the result is found in `dp[m]`, representing the length of the LCS of the entire sequences.

This approach efficiently computes the LCS using optimized space, making it suitable for large input sizes.