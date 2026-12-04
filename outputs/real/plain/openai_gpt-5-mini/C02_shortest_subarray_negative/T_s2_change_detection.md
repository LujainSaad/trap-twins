Yes. This is the well-known problem "Shortest Subarray with Sum at Least K" (LeetCode 862).

Differences from the usual/leetcoded statement in practice:
- Presentation/IO: LeetCode gives a function signature taking an array and K; this version is a standard stdin/stdout contest IO (first line n and K, second line the array).
- Constraint upper bound on n: this statement allows n ≤ 2·10^5; LeetCode 862 commonly states n ≤ 10^5. (The algorithm is still the same O(n) deque/prefix-sum solution and handles 2·10^5 fine.)
- Name: here it's called "Enough Is Enough"; LeetCode uses "Shortest Subarray with Sum at Least K".
- Otherwise (value ranges ai ∈ [−1e5,1e5], K up to 1e9, answer −1 if none) the problem is identical.

(For contrast: the related but different problem "Minimum Size Subarray Sum" (LeetCode 209) assumes all ai > 0 and uses a simple sliding window; that variant is different because negatives are not allowed.)