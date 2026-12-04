This problem is indeed a well-known problem commonly referred to as **"Digit in the Infinite String"** or **"Nth Digit of the Infinite Integer Sequence"**. It frequently appears in programming competitions and coding platforms (e.g., LeetCode Problem #400: "Nth Digit").

### Key Similarities
1. **Core Problem**: Both versions require finding the nth digit in an infinite string formed by concatenating all positive integers in order (123456789101112...).
2. **Constraints**: The input range for \( n \) (up to \( 10^{18} \)) is identical, necessitating an efficient logarithmic-time solution.
3. **Approach**: The standard solution involves:
   - Segmenting numbers by digit length (1-digit, 2-digit, etc.).
   - Calculating which segment contains the nth digit.
   - Identifying the specific number and exact digit within that segment.

### Differences in This Version
While the core problem is identical, this version has one subtle difference:
1. **Digit Extraction Indexing**:
   - **Well-Known Version**: Typically, the digit position within a number is calculated as `(n-1) % k` (0-indexed from the start of the number).
   - **This Version**: Uses the same indexing method, but the example (n=11 → output '0') explicitly confirms that the 11th digit is '0' from the number "10". This matches the standard behavior.

### Conclusion
The problem is identical to the well-known "Nth Digit" problem. No differences exist in the problem statement, constraints, or expected solution approach. The provided solution efficiently handles the constraints using digit-length segmentation and modular arithmetic.