Yes — this is the well-known "Two Sum" family of problems. More precisely it matches the "Count pairs with given sum" variant (sometimes called "Two Sum - count pairs" or "Count pairs with target sum").

Differences from the common/synoptic Two Sum problems:

- Objective: this version asks to count all pairs (i < j) whose sum is K. The canonical LeetCode "Two Sum" asks to return the indices of any one pair (or whether a pair exists), not to count all pairs.
- Multiplicity: here duplicate values are allowed and every distinct index-pair is counted (multiplicity matters). Some variants ask for a single pair or for unique value-pairs only.
- Output: a single integer count, not a pair of indices.
- Input ordering: this version gives an unsorted list. Some well-known variants (Two Sum II) assume the array is sorted and exploit two-pointer technique.
- Constraints and numeric ranges: n up to 2·10^5 and ai up to ±1e9 (K up to ±2e9), so algorithms must be O(n) or O(n log n) and the answer may need 64-bit storage (possible up to ~n(n-1)/2).
- Existence guarantees: some standard problems guarantee exactly one solution; this version has no such guarantee (there may be zero, one, or many pairs).