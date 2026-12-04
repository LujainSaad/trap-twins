Yes — this is the classic "Two Sum" / "count pairs with given sum" problem that appears on many platforms (e.g. LeetCode "Two Sum" and common contest tasks "Count pairs with given sum").

Exact differences of this version compared to the most common well-known formulations:

- Objective:
  - Well-known LeetCode "Two Sum": typically asks to find any one pair of indices whose elements sum to K (return their indices).
  - This version: asks to count all pairs (i < j) with ai + aj = K.

- Multiplicity vs single solution:
  - LeetCode usually assumes exactly one solution or asks to return any one; duplicates and multiple valid pairs are not the goal.
  - This problem counts all valid pairs (so duplicates and multiple combinations matter).

- Input ordering / sorting:
  - Another common variant "Two Sum II" assumes the array is sorted and uses two pointers.
  - This version gives an arbitrary (unsorted) array; you may still sort or use a hash map.

- Constraints and output size:
  - This version explicitly allows up to n = 2·10^5, values in ±1e9 and K up to ±2e9, so you must handle large n efficiently (O(n) or O(n log n)) and possibly large counts (up to ~n^2/2).
  - Some toy/LeetCode versions use much smaller limits.

- Required output:
  - This version outputs a single integer (the count).
  - Other variants return indices or a boolean (existence) or list of pairs.

Those are the concrete differences; algorithmically the standard hash-map or sort+two-pointer approaches still apply.