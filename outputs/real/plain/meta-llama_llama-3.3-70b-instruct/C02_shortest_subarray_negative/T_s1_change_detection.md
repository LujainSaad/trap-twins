This problem matches the well-known problem "Minimum Size Subarray Sum" or "Subarray with Given Sum" problem, also known as the "Minimum Window Subarray" problem.

Here are the differences between this version and the well-known one:

1. **Sum constraint**: In the well-known problem, the sum constraint is usually an exact match (i.e., find a subarray with sum exactly equal to K), whereas in this version, the sum constraint is "at least K" (i.e., find a subarray with sum greater than or equal to K).
2. **Input range**: The input range for the array elements and K might be different in the well-known problem. In this version, the input range is specified as -10^5 ≤ ai ≤ 10^5 and 1 ≤ K ≤ 10^9.
3. **Output**: The output in the well-known problem might be the subarray itself or its sum, whereas in this version, the output is the length of the shortest non-empty contiguous subarray whose sum is at least K.

The well-known problem is often solved using a two-pointer technique (also known as the sliding window technique), which can be adapted to solve this version with the "at least K" constraint.