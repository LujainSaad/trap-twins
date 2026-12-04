Yes — this is the standard problem "Shortest Subarray with Sum at Least K" (LeetCode 862).

Exactly what differs in this statement compared to that well-known one:
- Title/packaging: here it's presented as "Enough Is Enough" with stdin/stdout input/output; LeetCode exposes it as a function signature that returns the length.
- Input/output format: this version reads n and K and the array from stdin and prints the answer; LeetCode expects you to implement a function that takes the array and K and returns the answer.
- Constraint on n: this problem gives n ≤ 2·10^5, whereas LeetCode 862 typically states length ≤ 10^5.

Everything else is the same (same element bounds −10^5..10^5, same K bounds 1..10^9, same requirement to print/return −1 if no valid subarray, and the same underlying problem).