This problem matches the well-known problem "Maximum Subarray XOR" or "Maximum XOR Subarray". 

Here are the differences between this version and the well-known one:

1. **Input constraints**: The well-known problem typically has a larger input range (e.g., integers up to 2^31-1) and a larger array size (e.g., up to 10^6 elements). In this version, the integers are limited to 2^30-1 and the array size is up to 2*10^5 elements.
2. **No specific algorithm requirement**: The well-known problem often implies the use of a specific algorithm, such as a Trie-based approach or a prefix XOR array approach, to solve the problem efficiently. This version does not specify any particular algorithm, allowing for a brute-force solution (as in the provided code).
3. **No optimization requirement**: The well-known problem often requires optimizing the solution for large inputs, whereas this version does not explicitly mention optimization.

Note that the provided code has a time complexity of O(n^2), which may not be efficient for large inputs. A more efficient solution would use a Trie-based approach or a prefix XOR array approach, which can solve the problem in O(n) time complexity.