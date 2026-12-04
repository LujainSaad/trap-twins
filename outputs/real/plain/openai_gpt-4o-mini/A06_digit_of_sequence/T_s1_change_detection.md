Yes, this problem is closely related to the well-known problem often referred to as the "Digit Extraction Problem" or "Finding the k-th digit in a concatenated sequence of integers." This problem typically involves determining the k-th digit in the sequence formed by concatenating all positive integers (1, 2, 3, ...).

### Differences Between This Version and the Well-Known Problem:

1. **Input Constraints**:
   - **This Version**: The input `n` can be as large as \(10^{18}\), which requires an efficient algorithm that avoids generating the entire sequence.
   - **Well-Known Problem**: While the classic version may also deal with large values of `k`, it often assumes smaller ranges or provides solutions that may not be optimized for very large inputs.

2. **Output Specification**:
   - **This Version**: The output is specifically the digit at position `n`, where positions start at 1.
   - **Well-Known Problem**: The output is generally the k-th digit, but the indexing might vary (some problems may start from 0).

3. **Focus on Efficiency**:
   - **This Version**: The solution must be highly efficient, using mathematical calculations to determine ranges and indices without constructing the sequence.
   - **Well-Known Problem**: Some variations may allow for simpler brute-force approaches or may not emphasize efficiency as much, especially for smaller ranges.

4. **Handling of Large Numbers**:
   - **This Version**: The algorithm must handle very large numbers and potentially large ranges of digits efficiently, which is critical given the constraints.
   - **Well-Known Problem**: Many versions may not explicitly address the need for handling such large numbers or may not require the same level of optimization.

In summary, while the core concept of finding a specific digit in a concatenated sequence of integers is common, the constraints and requirements of this particular version necessitate a more sophisticated and efficient approach.