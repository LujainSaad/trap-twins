Yes — this is the well‑known "House Robber II" problem (the circular variant of the classic "House Robber" / maximum non‑adjacent sum problem).

Exact differences in this statement compared to the usual/standard formulations:
- Presentation/name: here it is called "Night Patrol" and houses "stand in a circle around a square" (flavor text). The underlying constraint (no two adjacent houses, and n and 1 are adjacent) is the same as the circular House Robber.
- Input/output format: this version is an I/O problem reading n and the ai from stdin and printing the answer, whereas many textbook/LeetCode statements give a function signature that takes an array and returns an integer.
- Numerical constraints: here n ≤ 2·10^5 and 0 ≤ ai ≤ 10^9. (Some problem instances/platforms use different limits; the algorithm is the same but you must use O(n) time and O(1) or O(n) memory and 64‑bit integers.)
- Single test case vs judge variations: this problem provides one test case via stdin (some online versions bundle multiple cases or interactive wrappers).

Algorithmically there is no additional twist: it is the standard circular house robber problem.