This problem matches the well-known "Minimum Size Subarray Sum" problem, also known as the "Subarray with Given Sum" or "Minimum Window Subarray" problem.

Here's what is different in this version compared to the well-known one:

1. **The well-known problem typically asks for the minimum window subarray with a sum equal to a given target sum**, whereas this version asks for the minimum window subarray with a sum **at least** equal to the given target sum K.
2. **The well-known problem often assumes that all elements in the array are non-negative**, whereas this version allows for negative elements in the array.
3. **The well-known problem may not always specify the range of input values**, whereas this version provides specific ranges for the input values (e.g., 1 ≤ n ≤ 2·10^5, 1 ≤ K ≤ 10^9, −10^5 ≤ ai ≤ 10^5).

These differences do not significantly change the overall approach to solving the problem, but they do require some adjustments to the solution to handle the additional constraints and requirements.