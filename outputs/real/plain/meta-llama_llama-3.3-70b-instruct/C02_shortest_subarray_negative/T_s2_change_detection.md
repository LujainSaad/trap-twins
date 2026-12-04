This problem matches the well-known "Minimum Size Subarray Sum" problem, also known as the "Subarray with Given Sum" or "Minimum Window Subarray" problem.

Here's what is different in this version compared to the well-known one:

1. **Target sum**: In the well-known problem, the target sum is usually a fixed value, whereas in this version, the target sum is given as an input `K`.
2. **Allowance for negative numbers**: The well-known problem often assumes that the array contains only non-negative integers, whereas this version allows the array to contain negative integers as well.
3. **No specific constraints on the array elements**: The well-known problem often has specific constraints on the array elements, such as being within a certain range (e.g., 0 to 1000), whereas this version has a range of -10^5 to 10^5.
4. **No specific constraints on the minimum length**: The well-known problem often has a specific constraint on the minimum length of the subarray (e.g., at least 1), whereas this version has an implicit constraint that the minimum length is 1 (since the problem asks for a non-empty contiguous subarray).

However, the core idea of finding the minimum length of a contiguous subarray with a sum greater than or equal to a target value remains the same.