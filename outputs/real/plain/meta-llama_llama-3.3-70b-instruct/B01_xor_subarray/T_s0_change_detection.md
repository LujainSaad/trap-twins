This problem matches the well-known problem "Maximum Subarray XOR" or "Maximum XOR Subarray".

The differences between this version and the well-known one are:

1. **Input constraints**: The well-known problem typically has a larger input range, often up to 2^31-1 or even larger. In this version, the input integers are limited to 0 ≤ ai < 2^30.
2. **No specific requirement for an efficient solution**: The well-known problem often requires an efficient solution, typically using a Trie or a similar data structure, to achieve a time complexity of O(n). In this version, the problem statement does not explicitly require an efficient solution, although a brute-force approach may not be feasible for large inputs.
3. **No requirement to find the subarray itself**: The well-known problem often asks to find the subarray that achieves the maximum XOR, whereas this version only asks for the maximum XOR value.

Note that the well-known problem is often solved using a Trie or a similar data structure to achieve an efficient solution. The provided Python code uses a brute-force approach, which may not be efficient for large inputs.