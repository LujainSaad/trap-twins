Yes, this problem matches a well-known problem called the **Longest Non-decreasing Subsequence (LNDS)**, which is a variant of the classic **Longest Increasing Subsequence (LIS)** problem.

### Key Differences from the Classic LIS Problem:
1. **Ordering Condition**:
   - **Classic LIS**: Requires strictly increasing subsequences (each element must be **greater than** the previous element).
   - **This Problem**: Relaxes the condition to allow non-decreasing subsequences (each element must be **greater than or equal to** the previous element).

2. **Algorithm Adjustment**:
   - **Classic LIS (strictly increasing)**: Uses `bisect.bisect_left` to find the first element ≥ current value for replacement.
   - **This Problem (non-decreasing)**: Uses `bisect.bisect_right` to find the first element **>** current value for replacement, allowing duplicates to extend the subsequence.

### Example Illustration:
For the input `[2, 2, 3, 1, 3, 3]`:
- **Classic LIS (strictly increasing)**: Length = 3 (e.g., `[2, 3]` or `[1, 3]`).
- **This Problem (non-decreasing)**: Length = 5 (e.g., `[2, 2, 3, 3, 3]`).

The solution leverages the same greedy approach with binary search as the classic LIS but adjusts the binary search strategy to accommodate equal elements, making it efficient for large inputs (O(n log n)).