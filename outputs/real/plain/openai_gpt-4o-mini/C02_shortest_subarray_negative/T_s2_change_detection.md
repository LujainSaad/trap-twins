Yes, this problem is closely related to the well-known "Minimum Size Subarray Sum" problem. The classic version of this problem is typically stated as follows:

### Classic Problem: Minimum Size Subarray Sum
- **Problem Statement**: Given an array of positive integers and a positive integer `S`, find the minimal length of a contiguous subarray of which the sum is at least `S`. If there isn't one, return 0 instead.
  
### Differences in This Version
1. **Input Constraints**:
   - In the classic problem, the array consists of **only positive integers**. In this version, the array can contain both **positive and negative integers** (with values ranging from -100,000 to 100,000).
   
2. **Output Requirements**:
   - The classic problem returns `0` if no valid subarray exists. In this version, it returns `-1` if no subarray with a sum of at least `K` can be found.

3. **Target Value**:
   - The classic problem uses a target sum `S` which is always positive. In this version, the target `K` can also be any positive integer (from 1 to 1,000,000,000).

4. **Handling of Negative Numbers**:
   - The presence of negative numbers in this version means that the sum of a subarray can decrease, which complicates the problem. In the classic version, since all numbers are positive, any contiguous subarray will have a non-decreasing sum as you extend it.

These differences make the current problem more complex and require a more careful approach to ensure that the subarray sums are calculated correctly, especially when negative numbers are involved. The sliding window technique used in both problems is still applicable, but the handling of the indices and the conditions for valid subarrays must be adjusted to account for the possibility of negative values.