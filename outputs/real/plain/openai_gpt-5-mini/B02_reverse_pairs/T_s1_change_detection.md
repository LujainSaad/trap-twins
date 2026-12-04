Yes — this is the classic "Reverse Pairs" problem (commonly known as LeetCode 493: Reverse Pairs).

Differences in this version compared to the common statement:
- Input/output form: here it is a standard input / standard output programming-contest style problem (read n and the array, print the count) rather than a library/function return format.
- Explicit constraints: this statement gives n ≤ 2·10^5 and ai in [−10^9, 10^9]; common online instances (e.g. LeetCode) may use different bounds.
- Nothing else changes about the core task: the pair condition is identical (count i < j with ai > 2·aj), negative values are allowed here, and the expected numeric range means the answer may need 64-bit (or Python big int) to hold up to O(n^2) pairs.