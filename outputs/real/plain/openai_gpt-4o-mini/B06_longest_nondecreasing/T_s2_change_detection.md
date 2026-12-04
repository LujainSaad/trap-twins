Yes, this problem is a variant of the well-known problem called the **Longest Increasing Subsequence (LIS)** problem. 

### Similarities:
- Both problems involve finding a subsequence of a given sequence where the elements are in a specific order.
- Both problems can be solved using dynamic programming or binary search techniques, leading to similar time complexities (O(n log n)).

### Differences:
1. **Order Requirement**:
   - **Longest Increasing Subsequence (LIS)**: Requires that each element in the subsequence be strictly greater than the previous one (i.e., \( a_i < a_j \) for \( i < j \)).
   - **Longest Non-Decreasing Subsequence (LNDS)**: Allows elements to be equal, meaning that each element can be greater than or equal to the previous one (i.e., \( a_i \leq a_j \) for \( i < j \)).

2. **Output**:
   - The output for both problems is the length of the respective subsequences, but the subsequences themselves may differ due to the inclusion of equal elements in the LNDS.

3. **Implementation Considerations**:
   - While the algorithms for both problems are similar, the handling of equal elements in the LNDS requires using `bisect_right` (which allows duplicates) instead of `bisect_left` (which would only allow strictly increasing sequences).

In summary, the primary distinction lies in the allowance of equal elements in the subsequence for the non-decreasing version, which broadens the set of valid subsequences compared to the strictly increasing version.