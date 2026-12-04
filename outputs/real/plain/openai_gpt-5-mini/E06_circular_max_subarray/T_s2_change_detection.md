Yes — this is the classic "Maximum Circular Subarray Sum" problem (aka Maximum Sum in a Circular Array, LeetCode 918). The standard solution is Kadane's algorithm for the non-wrapping max subarray plus Kadane for the min subarray to get the wrapping case (total − min), with a special-case when all elements are negative.

Differences in this particular statement compared to the usual well-known formulations:
- Effectively none algorithmically: the model (a circular array, choose a non-empty contiguous stretch, maximize sum) is the same.
- Minor/formatting differences only:
  - This statement explicitly requires a non-empty stretch; some informal variants allow the empty subarray (sum 0), which would change the answer when all numbers are negative.
  - Input/output and numeric constraints are specified here (n ≤ 2·10^5, ai in [−10^9,10^9]); other sources may state different bounds, but the algorithm is unchanged.
  - This version asks only for the maximum sum (not the indices of the subarray), whereas some problems may also request the segment itself.