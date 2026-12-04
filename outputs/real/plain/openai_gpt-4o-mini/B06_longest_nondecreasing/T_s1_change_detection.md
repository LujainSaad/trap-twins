Yes, this problem is closely related to the well-known problem of finding the **Longest Increasing Subsequence (LIS)**. The Longest Increasing Subsequence problem is a classic problem in computer science and is often solved using dynamic programming techniques.

### Differences between the two problems:

1. **Condition on Subsequences**:
   - **Longest Increasing Subsequence (LIS)**: The subsequence must consist of strictly increasing elements, meaning each subsequent element must be greater than the previous one.
   - **Longest Non-Decreasing Subsequence (LNDS)**: The subsequence allows for equal elements, meaning each subsequent element can be greater than or equal to the previous one.

2. **Example**:
   - For the sequence `[2, 2, 3, 1, 3, 3]`, the longest increasing subsequence would be `[2, 3]` (length 2), while the longest non-decreasing subsequence would be `[2, 2, 3, 3, 3]` (length 5).

3. **Implementation**:
   - The algorithm for finding the longest non-decreasing subsequence can be adapted from the longest increasing subsequence algorithm. The main difference in implementation is the use of `bisect_right` instead of `bisect_left` when determining the position to insert or replace elements in the `tails` list. This allows for equal elements to be included in the subsequence.

### Summary:
While both problems are similar in nature and can be solved using similar techniques, the key difference lies in the strictness of the ordering condition: strictly increasing for LIS versus non-decreasing for LNDS.