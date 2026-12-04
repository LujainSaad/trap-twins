Yes. This is the standard "Shortest Subarray with Sum at Least K" problem (commonly seen as LeetCode 862).

Differences in this specific statement compared to the well-known version:
- I/O format: here it is a competitive-programming style input (n, K on first line, array on second, read from stdin) and you print the length or -1 to stdout; LeetCode/other formulations usually expose a function that returns the answer.
- Problem title/packaging: this statement is titled "Enough Is Enough" (or appears in a contest setting) whereas the canonical name is "Shortest Subarray with Sum at Least K".
- Explicit numeric limits: this statement gives n ≤ 2·10^5 and ai in [−10^5, 10^5]. (LeetCode/other versions may use different limit values in their constraints.)

Otherwise the task, objective, and required algorithmic approach (prefix sums + monotonic deque) are the same.