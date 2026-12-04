Yes. This is the classic "nth digit in the infinite integer sequence 123456789101112..." problem, often referred to as Champernowne's constant digit retrieval or as "Nth Digit" (LeetCode 400).

Differences in this version compared to the usual/well-known statement:
- Constraint: n can be as large as 10^18 here. Many common problem statements (e.g. some online judges or tutorials) use smaller limits (e.g. up to 2^31−1 or about 10^9). The larger limit affects implementation choices (use 64-bit integers and avoid slow approaches).
- Input format: this version is a single integer read from standard input (some variants allow multiple queries or different I/O formats).
- Otherwise it is the same: 1-based indexing, concatenation of positive integers in base 10, and the task is to output the digit at position n.