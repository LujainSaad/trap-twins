
To solve this problem, we need to count the number of distinct pairs of weights in a sorted list that sum up to exactly K grams. The weights are given in non-decreasing order, and we must efficiently count all valid pairs without resorting to a brute-force O(n^2) approach due to the large input size constraint.

### Approach
1. **Two Pointers Technique**: We use two pointers, `left` starting at the beginning of the array and `right` starting at the end. This technique leverages the sorted nature of the array to efficiently find pairs that sum to K.
2. **Handling Duplicates**: Since the array can contain duplicate values, we need to account for all possible pairs formed by these duplicates. When the sum of the elements at `left` and `right` equals K:
   - If the elements are the same, the number of pairs in the