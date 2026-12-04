This problem appears to be a variation of the "Counting Inversions" problem, which is a well-known problem in the field of algorithms.

The main differences between this problem and the traditional "Counting Inversions" problem are:

1. **Condition for inversion**: In the traditional problem, an inversion is defined as a pair of indices (i, j) with i < j and ai > aj. In this version, the condition is ai > 2 * aj.
2. **No specific requirement for efficient solution**: The traditional "Counting Inversions" problem often requires an efficient solution with a time complexity of O(n log n), whereas this version does not specify any such requirement.

Note that the solution provided earlier has a time complexity of O(n^2), which may not be efficient for large inputs. A more efficient solution can be developed using techniques similar to those used for the traditional "Counting Inversions" problem, such as using a modified merge sort algorithm.