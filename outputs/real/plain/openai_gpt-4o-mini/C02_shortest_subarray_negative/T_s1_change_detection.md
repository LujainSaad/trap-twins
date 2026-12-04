Yes, this problem is closely related to the well-known "Minimum Size Subarray Sum" problem. Both problems involve finding a contiguous subarray that meets a certain sum condition. Here are the key similarities and differences between the two:

### Similarities:
1. **Contiguous Subarray**: Both problems require finding a contiguous subarray within a given array.
2. **Sum Condition**: Both problems involve a sum condition that must be met (in this case, the sum must be at least \( K \)).
3. **Optimization Goal**: Both problems aim to minimize the length of the subarray that meets the sum condition.

### Differences:
1. **Sum Condition**:
   - **Minimum Size Subarray Sum**: The condition is typically to find a subarray whose sum is **exactly** equal to a given value \( S \).
   - **Enough Is Enough**: The condition is to find a subarray whose sum is **at least** \( K \), which allows for a broader range of valid subarrays.

2. **Input Constraints**:
   - The constraints for the values in the array can differ. In this problem, the elements can be negative, which can affect the sum calculations and the approach to finding the subarray.
   - The range of \( K \) and the size of the array \( n \) can also differ in the two problems.

3. **Output**:
   - In the "Minimum Size Subarray Sum" problem, if no valid subarray is found, the output is often 0 or some indication of impossibility.
   - In the "Enough Is Enough" problem, the output is specifically \(-1\) if no valid subarray exists.

### Conclusion:
While both problems share a common theme of finding a subarray based on sum conditions, the differences in the sum criteria (at least vs. exactly) and the handling of negative numbers make the "Enough Is Enough" problem a distinct variation of the "Minimum Size Subarray Sum" problem.