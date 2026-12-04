Yes, this problem matches the well-known **Longest Non-decreasing Subsequence (LNDS)** problem, which is a variant of the classic **Longest Increasing Subsequence (LIS)** problem.

### Key Differences from Classic LIS:
1. **Condition on Elements**:
   - **Classic LIS**: Requires strictly increasing subsequences (each element must be **greater than** the previous).
   - **This Problem**: Allows non-decreasing subsequences (each element can be **greater than or equal to** the previous).

2. **Algorithm Adjustment**:
   - **Classic LIS (strictly increasing)**: Uses `bisect_left` to find the first element ≥ current value (ensures strict increase).
   - **This Problem (non-decreasing)**: Uses `bisect_right` to find the position after the last occurrence of the current value (allows duplicates to extend sequences).

### Why the Difference Matters
The relaxation to non-decreasing sequences changes how duplicates are handled. In the classic LIS, duplicates would terminate sequence extensions, but in LNDS, duplicates can extend sequences. The algorithm adapts by using `bisect_right` to maintain the smallest possible tail values while permitting equal elements, ensuring optimal subsequence construction. 

The solution remains efficient at **O(n log n)** time complexity, matching the optimal approach for both variants.