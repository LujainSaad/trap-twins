Yes, this problem matches a well-known problem called "Find the Digit at Position N in the Concatenation of Integers" or "Digit at Position N in the Concatenation of Integers". However, a more specific and well-known version of this problem is the "Find the kth Digit in the Concatenation of 1 to n" problem, which is a LeetCode problem (problem 400).

Here's what's different in this version compared to the LeetCode problem:

1. **Input range**: The input range in this problem is `1 ≤ n ≤ 10^18`, whereas in the LeetCode problem, it's `1 ≤ k ≤ 10^9`.
2. **Problem statement**: The LeetCode problem asks for the kth digit in the concatenation of integers from 1 to n, whereas this problem asks for the digit at position n in the concatenation of all positive integers.
3. **Output**: The LeetCode problem asks for the kth digit, whereas this problem asks for the digit at position n.
4. **Approach**: Due to the differences in the problem statement, the approach to solve this problem is slightly different from the LeetCode problem. This problem requires finding the length of the numbers that the nth digit belongs to, whereas the LeetCode problem requires finding the number that the kth digit belongs to.